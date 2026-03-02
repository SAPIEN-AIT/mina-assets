"""Mina robot asset paths.

Usage
-----
    from mina_assets import LEAP_HAND_SCENE, ARM_SCENE

All constants are :class:`pathlib.Path` objects pointing to MJCF scene
files inside this package's ``data/`` directory.
"""

from pathlib import Path

# Root of the data directory (sibling of this Python package)
_DATA = Path(__file__).resolve().parents[1] / "data"

# ── MJCF scene files ──────────────────────────────────────────────────────

LEAP_HAND_SCENE: Path = _DATA / "robots" / "leap_hand" / "scene.xml"
"""LEAP hand MuJoCo scene (mocap-proxy + right hand)."""

ARM_SCENE: Path = _DATA / "robots" / "berkeley_humanoid_lite_arm" / "bhl_arm_scene.xml"
"""Berkeley Humanoid Lite arm-only MuJoCo scene (both arms, torso fixed)."""
