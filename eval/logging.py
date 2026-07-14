from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict


def log_decision(path: str, payload: Dict[str, Any]) -> None:
    """Write a decision trace to disk as JSON."""

    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def log_tool_call(path: str, payload: Dict[str, Any]) -> None:
    """Append a tool-call trace to disk."""

    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    existing = []
    if output_path.exists():
        existing = json.loads(output_path.read_text(encoding="utf-8"))
    existing.append(payload)
    output_path.write_text(json.dumps(existing, indent=2), encoding="utf-8")
