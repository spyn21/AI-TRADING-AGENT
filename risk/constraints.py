from __future__ import annotations

from pathlib import Path
from typing import Any, Dict


def _read_max_position_size() -> float:
    config_path = Path(__file__).resolve().parents[1] / "config" / "settings.yaml"
    if not config_path.exists():
        return 100_000.0

    for line in config_path.read_text(encoding="utf-8").splitlines():
        if "max_position_size" in line:
            try:
                return float(line.split(":", 1)[1].strip())
            except ValueError:
                return 100_000.0
    return 100_000.0


def enforce_constraints(idea: Dict[str, Any]) -> Dict[str, Any]:
    """Apply simple exposure constraints to a trade idea."""

    idea = dict(idea)
    max_size = _read_max_position_size()
    if idea.get("size", 0) > max_size:
        idea["size"] = max_size
    return idea
