#!/usr/bin/env python3
"""
Walkthrough Structural Validation Script

This script validates that walkthrough documentation exists and has the correct structure.
It does NOT execute walkthroughs - that's run_walkthrough.py's job.

This runs in CI to ensure walkthrough files are present and well-formed.

Exit codes:
  0: All walkthrough files valid
  1: Structural validation failures
"""

import sys
from pathlib import Path


def check_walkthrough_structure(file_path: Path) -> tuple[bool, list[str]]:
    """
    Check that a walkthrough file has the required structure.

    Required elements:
    - Command section
    - Expected section
    - Actual section
    - Verdict section
    """
    if not file_path.exists():
        return False, [f"File does not exist: {file_path}"]

    content = file_path.read_text()
    errors = []

    required_sections = ["**Command:**", "**Expected:**", "**Actual:**", "**Verdict:**"]
    for section in required_sections:
        if section not in content:
            errors.append(f"Missing required section: {section}")

    if "Pass" not in content and "Fail" not in content:
        errors.append("No Pass/Fail verdict found")

    return len(errors) == 0, errors


def find_walkthrough_files(docs_root: Path) -> list[Path]:
    """Find all walkthrough files."""
    walkthrough_dir = docs_root / "walkthroughs"
    if not walkthrough_dir.exists():
        return []
    return list(walkthrough_dir.glob("*.walkthrough.md"))


def main() -> int:
    """Run walkthrough structural validation."""
    project_root = Path(__file__).parent.parent
    docs_root = project_root / "docs"

    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("📝 Walkthrough Structural Validation")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    walkthrough_files = find_walkthrough_files(docs_root)

    if not walkthrough_files:
        print("⚠️  No walkthrough files found")
        print(f"   Expected location: {docs_root / 'walkthroughs'}")
        print(
            "   This is OK for initial setup, but walkthroughs are required before stage promotion"
        )
        return 0

    all_valid = True
    for file_path in walkthrough_files:
        valid, errors = check_walkthrough_structure(file_path)
        if valid:
            print(f"✅ {file_path.name}")
        else:
            print(f"❌ {file_path.name}")
            for error in errors:
                print(f"   - {error}")
            all_valid = False

    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    if all_valid:
        print(f"✅ All {len(walkthrough_files)} walkthrough files have valid structure")
        return 0
    print("❌ Some walkthrough files have structural issues")
    return 1


if __name__ == "__main__":
    sys.exit(main())
