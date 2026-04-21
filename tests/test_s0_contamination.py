"""Stage 0 contamination probes."""

from pathlib import Path

import pytest


@pytest.mark.contamination
def test_s0_has_no_stage_implementation_directories() -> None:
    """Verify S0 has not leaked implementation directories from future stages."""
    project_root = Path(__file__).resolve().parent.parent
    src_root = project_root / "src"

    disallowed_stage_dirs = {
        "core",
        "simulation",
        "market",
        "agent",
        "decision",
        "integration",
        "bec",
    }
    present_dirs = {path.name for path in src_root.iterdir() if path.is_dir()}

    leaked = sorted(disallowed_stage_dirs & present_dirs)
    assert not leaked, f"S0 must not contain stage implementation directories yet: {leaked}"
