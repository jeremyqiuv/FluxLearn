"""Helpers to persist and format missions for other tooling."""

import json
from pathlib import Path
from typing import Dict


def mission_to_json(mission: Dict[str, str]) -> str:
    """Return a pretty-printed JSON payload describing a mission."""
    return json.dumps(mission, indent=2, ensure_ascii=False)


def dump_mission(mission: Dict[str, str], path: Path) -> None:
    """Append the mission to a file for future retrospectives."""
    payload = mission_to_json(mission)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(payload)
        handle.write("\n")
