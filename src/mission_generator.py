import random
from dataclasses import dataclass
from typing import Dict, Sequence

from src.mission_data import MISSION_CLUSTERS


@dataclass(frozen=True)
class MissionSlice:
    label: str
    options: Sequence[str]


def pick_slice(slice_info: MissionSlice) -> str:
    """Pick a mission chunk from the provided slice."""
    return random.choice(slice_info.options)


def build_mission() -> Dict[str, str]:
    """Generate a mission that mixes a focus topic, accountability checkpoint, and micro-challenge."""
    mission: Dict[str, str] = {}
    for label, options in MISSION_CLUSTERS.items():
        mission[label] = pick_slice(MissionSlice(label=label, options=options))
    return mission


def serialize_mission(mission: Dict[str, str]) -> str:
    """Create a human-friendly output that can later be piped to a web UI."""
    return "\n".join(f"{key.title().replace('_', ' ')}: {value}" for key, value in mission.items())


def main() -> None:
    mission = build_mission()
    print(serialize_mission(mission))


if __name__ == "__main__":
    main()
