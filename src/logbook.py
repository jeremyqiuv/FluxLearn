from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Sequence


@dataclass
class MissionRecord:
    mission: Dict[str, str]
    timestamp: datetime = field(default_factory=datetime.utcnow)
    note: str = ""


class MissionLog:
    """Keep a handwritten log of each mission run for posterity."""

    def __init__(self) -> None:
        self._entries: List[MissionRecord] = []

    def log(self, mission: Dict[str, str], note: str = "") -> MissionRecord:
        record = MissionRecord(mission=dict(mission), note=note)
        self._entries.append(record)
        return record

    def entries(self) -> Sequence[MissionRecord]:
        return self._entries[:]

    def latest_summary(self) -> str:
        if not self._entries:
            return "No missions logged yet."
        head = self._entries[-1]
        label = head.note or "auto mission"
        return f"{head.timestamp.isoformat()} - {label}"
