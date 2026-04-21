"""
Smoke test to verify testing infrastructure is working.

This test serves as a canary to ensure:
- pytest is configured correctly
- test discovery works
- markers are recognized
- the testing loop is functional

This file will remain until Stage 1 implements real tests.
"""

import sys
from pathlib import Path

import hypothesis
import pytest


@pytest.mark.unit
def test_smoke_infrastructure() -> None:
    """Verify testing infrastructure is operational."""
    assert True, "If this fails, pytest itself is broken"


@pytest.mark.unit
def test_smoke_imports() -> None:
    """Verify Python standard library imports work."""
    assert sys.version_info >= (3, 11), "Python 3.11+ required"
    assert Path(__file__).exists(), "Test file should exist"


@pytest.mark.unit
def test_smoke_hypothesis_available() -> None:
    """Verify hypothesis is available for property-based testing."""
    assert hypothesis is not None, "Hypothesis should be importable"


@pytest.mark.integration
def test_smoke_project_structure() -> None:
    """Verify project structure exists."""
    project_root = Path(__file__).parent.parent

    assert (project_root / "src").exists(), "src/ directory should exist"
    assert (project_root / "tests").exists(), "tests/ directory should exist"
    assert (project_root / "scripts").exists(), "scripts/ directory should exist"
    assert (project_root / "pyproject.toml").exists(), "pyproject.toml should exist"
    assert (project_root / "Makefile").exists(), "Makefile should exist"
