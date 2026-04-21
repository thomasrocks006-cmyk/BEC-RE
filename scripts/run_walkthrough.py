#!/usr/bin/env python3
"""
Functional Walkthrough Script

This script validates system behavior, not just code correctness.
It answers the question: "Does the system behave correctly?"

Walkthroughs verify:
  - End-to-end workflows function as expected
  - Outputs are correct and meaningful
  - System state transitions are valid
  - Integration points work correctly

This is the difference between "code works" and "system works".

Exit codes:
  0: All walkthroughs passed
  1: Walkthrough failures detected
"""

import subprocess
import sys
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path


@dataclass
class WalkthroughTest:
    """Defines a functional walkthrough test."""

    name: str
    description: str
    test_func: Callable[[], tuple[bool, str]]
    stage: int


class WalkthroughRunner:
    """Runs functional walkthrough tests."""

    def __init__(self, project_root: Path):
        self.project_root = project_root
        self.src_root = project_root / "src"
        self.tests: list[WalkthroughTest] = []
        self._register_tests()

    def _register_tests(self) -> None:
        """Register all walkthrough tests."""
        # Stage 1 walkthroughs
        self.tests.append(
            WalkthroughTest(
                name="S1: Core Imports",
                description="Verify core primitives can be imported",
                test_func=self._test_s1_imports,
                stage=1,
            )
        )

        # More tests will be added as stages are built

    def _test_s1_imports(self) -> tuple[bool, str]:
        """Test that core modules can be imported."""
        if not (self.src_root / "core").exists():
            return True, "Stage 1 not yet implemented (OK)"

        try:
            # Try importing core modules
            test_code = """
import sys
sys.path.insert(0, 'src')
from core import *
print('Core imports successful')
"""
            result = subprocess.run(
                ["python", "-c", test_code],
                cwd=self.project_root,
                capture_output=True,
                text=True,
                timeout=5,
                check=False,
            )

            if result.returncode == 0:
                return True, "Core modules import successfully"
            return False, f"Import failed: {result.stderr}"
        except subprocess.TimeoutExpired:
            return False, "Import test timed out"
        except Exception as e:
            return False, f"Unexpected error: {e}"

    def run_all(self) -> int:
        """
        Run all registered walkthrough tests.

        Returns:
            Exit code (0 = success, 1 = failures)
        """
        if not self.tests:
            print("⚠️  No walkthrough tests registered yet")
            print("   (This is OK for initial setup)")
            return 0

        print(f"Running {len(self.tests)} walkthrough test(s)...\n")

        passed = 0
        failed = 0
        skipped = 0

        for test in self.tests:
            print(f"🚶 {test.name}")
            print(f"   {test.description}")

            try:
                success, message = test.test_func()

                if success:
                    print(f"   ✅ {message}")
                    if "not yet implemented" in message.lower():
                        skipped += 1
                    else:
                        passed += 1
                else:
                    print(f"   ❌ {message}")
                    failed += 1
            except Exception as e:
                print(f"   ❌ Exception: {e}")
                failed += 1

            print()

        # Summary
        print("─" * 70)
        print(f"Walkthrough Results: {passed} passed, {failed} failed, {skipped} skipped")
        print("─" * 70)

        if failed > 0:
            return 1
        print("✅ All walkthroughs passed")
        return 0


def main() -> int:
    """Main entry point."""
    # Determine project root
    script_path = Path(__file__).resolve()
    project_root = script_path.parent.parent

    print("Functional Walkthrough Validation")
    print(f"Project root: {project_root}")
    print()

    runner = WalkthroughRunner(project_root)
    return runner.run_all()


if __name__ == "__main__":
    sys.exit(main())
