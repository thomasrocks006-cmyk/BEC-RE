"""Stage 0 gate tests for infrastructure completeness."""

from pathlib import Path

import pytest


@pytest.mark.stage_gate
def test_s0_required_infrastructure_exists() -> None:
    """Verify all required S0 infrastructure files exist."""
    project_root = Path(__file__).resolve().parents[2]

    required_paths = [
        project_root / "AGENTS.md",
        project_root / ".github" / "copilot-instructions.md",
        project_root / ".github" / "instructions" / "core.instructions.md",
        project_root / ".github" / "instructions" / "docs.instructions.md",
        project_root / ".github" / "instructions" / "runtime.instructions.md",
        project_root / ".github" / "instructions" / "testing.instructions.md",
        project_root / ".github" / "prompts" / "build-stage.prompt.md",
        project_root / ".github" / "prompts" / "review-stage.prompt.md",
        project_root / ".github" / "prompts" / "walkthrough.prompt.md",
        project_root / ".devcontainer" / "devcontainer.json",
        project_root / ".devcontainer" / "Dockerfile",
        project_root / "Makefile",
        project_root / "pyproject.toml",
        project_root / "scripts" / "architecture_check.py",
        project_root / "scripts" / "run_walkthrough.py",
        project_root / "scripts" / "verify_walkthrough.py",
        project_root / "docs" / "doctrine" / "01-implementation-spec.md",
        project_root / "docs" / "doctrine" / "02-activation-gate-register.md",
        project_root / "docs" / "doctrine" / "03-assumption-register.md",
        project_root / "docs" / "doctrine" / "04-defer-register.md",
        project_root / "docs" / "doctrine" / "05-architecture-decision-log.md",
    ]

    missing = [str(path.relative_to(project_root)) for path in required_paths if not path.exists()]
    assert not missing, f"Missing required S0 infrastructure: {missing}"


@pytest.mark.stage_gate
def test_s0_skills_and_walkthrough_assets_exist() -> None:
    """Verify specialist skills and walkthrough documentation are present."""
    project_root = Path(__file__).resolve().parents[2]

    skill_files = sorted((project_root / "skills").glob("*/SKILL.md"))
    walkthrough_files = sorted((project_root / "docs" / "walkthroughs").glob("*.walkthrough.md"))

    assert len(skill_files) == 5, f"Expected 5 skill files, found {len(skill_files)}"
    assert walkthrough_files, "Expected at least one walkthrough file for S0 evidence"


@pytest.mark.stage_gate
def test_s0_source_and_test_roots_are_bootstrapped() -> None:
    """Verify the repository has bootstrapped source and test roots for staged work."""
    project_root = Path(__file__).resolve().parents[2]

    assert (project_root / "src" / "__init__.py").exists(), "src package should be bootstrapped"
    assert (project_root / "tests" / "__init__.py").exists(), "tests package should be bootstrapped"
    assert (project_root / "tests" / "test_smoke.py").exists(), "smoke tests should exist"
