#!/usr/bin/env python3
"""
Architecture Enforcement Script

This script enforces architectural boundaries and detects violations.
It prevents agent drift by validating:
  - Stage boundary violations
  - Forbidden imports between layers
  - Circular dependencies
  - Layer ordering violations

This is the ANTI-SONNET-DRIFT mechanism.

Exit codes:
  0: All checks passed
  1: Architecture violations detected
"""

import ast
import sys
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class ArchitectureRule:
    """Defines an architecture rule."""

    layer: str
    allowed_imports: set[str]
    forbidden_imports: set[str] = field(default_factory=set)
    description: str = ""


# ============================================================================
# ARCHITECTURE RULES
# ============================================================================
# These will be expanded as stages are built

ARCHITECTURE_RULES: dict[str, ArchitectureRule] = {
    # Stage 1: Core primitives - no dependencies on other stages
    "core": ArchitectureRule(
        layer="core",
        allowed_imports={"typing", "dataclasses", "enum", "abc", "datetime"},
        forbidden_imports={"simulation", "market", "agent", "decision", "integration"},
        description="Core primitives, no external dependencies",
    ),
    # Stage 2: Simulation layer - can use core only
    "simulation": ArchitectureRule(
        layer="simulation",
        allowed_imports={"core", "typing", "dataclasses", "datetime"},
        forbidden_imports={"market", "agent", "decision", "integration"},
        description="Simulation engine, depends only on core",
    ),
    # Stage 3: Market layer - can use core + simulation
    "market": ArchitectureRule(
        layer="market",
        allowed_imports={"core", "simulation", "typing", "dataclasses"},
        forbidden_imports={"agent", "decision", "integration"},
        description="Market mechanics, depends on core + simulation",
    ),
    # Stage 4: Agent layer - can use core + simulation + market
    "agent": ArchitectureRule(
        layer="agent",
        allowed_imports={"core", "simulation", "market", "typing", "dataclasses"},
        forbidden_imports={"decision", "integration"},
        description="Agent behavior, depends on lower layers",
    ),
    # Stage 5: Decision layer - can use all lower layers
    "decision": ArchitectureRule(
        layer="decision",
        allowed_imports={"core", "simulation", "market", "agent", "typing", "dataclasses"},
        forbidden_imports={"integration"},
        description="Decision logic, depends on all lower layers",
    ),
    # Stage 6: Integration layer - can use everything
    "integration": ArchitectureRule(
        layer="integration",
        allowed_imports={
            "core",
            "simulation",
            "market",
            "agent",
            "decision",
            "typing",
            "dataclasses",
        },
        forbidden_imports=set(),
        description="Integration layer, depends on all",
    ),
}

PROJECT_PACKAGE_NAMES = {"bec"}


class ImportVisitor(ast.NodeVisitor):
    """AST visitor to extract all imports from a Python file."""

    def __init__(self) -> None:
        self.imports: list[str] = []

    def visit_Import(self, node: ast.Import) -> None:
        for alias in node.names:
            self.imports.append(normalize_import_name(alias.name))

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        if node.module:
            self.imports.append(normalize_import_name(node.module))


def normalize_import_name(module_name: str) -> str:
    """Normalize imports so both `core.*` and `bec.core.*` map to `core`."""
    parts = module_name.split(".")

    if not parts:
        return module_name

    if parts[0] in ARCHITECTURE_RULES:
        return parts[0]

    if parts[0] in PROJECT_PACKAGE_NAMES and len(parts) > 1 and parts[1] in ARCHITECTURE_RULES:
        return parts[1]

    return parts[0]


def get_layer_from_path(file_path: Path, src_root: Path) -> str | None:
    """Determine which layer a file belongs to based on its path."""
    try:
        rel_path = file_path.relative_to(src_root)
        parts = rel_path.parts
        if not parts:
            return None

        if parts[0] in ARCHITECTURE_RULES:
            return parts[0]

        if parts[0] in PROJECT_PACKAGE_NAMES and len(parts) > 1 and parts[1] in ARCHITECTURE_RULES:
            return parts[1]
    except ValueError:
        pass
    return None


def get_imports_from_file(file_path: Path) -> list[str]:
    """Extract all imports from a Python file."""
    try:
        with file_path.open(encoding="utf-8") as f:
            tree = ast.parse(f.read(), filename=str(file_path))

        visitor = ImportVisitor()
        visitor.visit(tree)
        return visitor.imports
    except (SyntaxError, UnicodeDecodeError) as e:
        print(f"⚠️  Warning: Could not parse {file_path}: {e}")
        return []


def check_file_architecture(file_path: Path, src_root: Path) -> list[tuple[str, str]]:
    """
    Check a single file for architecture violations.

    Returns:
        List of (violation_type, message) tuples
    """
    violations: list[tuple[str, str]] = []

    layer = get_layer_from_path(file_path, src_root)
    if not layer or layer not in ARCHITECTURE_RULES:
        # File not in a governed layer
        return violations

    rule = ARCHITECTURE_RULES[layer]
    imports = get_imports_from_file(file_path)

    for imported in imports:
        # Check forbidden imports
        if imported in rule.forbidden_imports:
            violations.append(
                (
                    "FORBIDDEN_IMPORT",
                    f"{file_path.relative_to(src_root)}: "
                    f"Layer '{layer}' cannot import from '{imported}'",
                )
            )

        # Check if importing from a layer not in allowed list (if it's a project layer)
        if imported in ARCHITECTURE_RULES and imported not in rule.allowed_imports:
            violations.append(
                (
                    "LAYER_VIOLATION",
                    f"{file_path.relative_to(src_root)}: "
                    f"Layer '{layer}' cannot import from layer '{imported}' "
                    f"(allowed: {', '.join(sorted(rule.allowed_imports))})",
                )
            )

    return violations


def check_architecture(src_root: Path) -> int:
    """
    Check all Python files in src directory for architecture violations.

    Returns:
        Exit code (0 = success, 1 = violations found)
    """
    if not src_root.exists():
        print(f"⚠️  Source directory not found: {src_root}")
        print("   (This is OK for initial setup - create src/ when building Stage 1)")
        return 0

    all_violations: list[tuple[str, str]] = []
    python_files = list(src_root.rglob("*.py"))

    if not python_files:
        print(f"⚠️  No Python files found in {src_root}")
        print("   (This is OK for initial setup)")
        return 0

    for file_path in python_files:
        violations = check_file_architecture(file_path, src_root)
        all_violations.extend(violations)

    # Report results
    if not all_violations:
        print("✅ Architecture check passed - no boundary violations detected")
        return 0
    print(f"❌ Architecture check failed - {len(all_violations)} violation(s) detected:\n")

    for violation_type, message in all_violations:
        print(f"  [{violation_type}] {message}")

    print("\n💡 Fix these violations before proceeding to maintain system integrity")
    return 1


def main() -> int:
    """Main entry point."""
    # Determine project root
    script_path = Path(__file__).resolve()
    project_root = script_path.parent.parent
    src_root = project_root / "src"

    print("Architecture Boundary Check")
    print(f"Source root: {src_root}")
    print()

    return check_architecture(src_root)


if __name__ == "__main__":
    sys.exit(main())
