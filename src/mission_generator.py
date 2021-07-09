import random
from dataclasses import dataclass
from typing import Dict, Sequence


@dataclass(frozen=True)
class MissionSlice:
    label: str
    options: Sequence[str]


def pick_slice(slice_info: MissionSlice) -> str:
    """Pick a mission chunk from the provided slice."""
    return random.choice(slice_info.options)


def build_mission() -> Dict[str, str]:
    """Generate a mission that mixes a focus topic, accountability checkpoint, and micro-challenge."""
    focus = MissionSlice(
        label="focus_topic",
        options=[
            "study the latest account abstraction proposals",
            "play with a tiny zk-dark mode web page",
            "map out the data flow for a decentralized auth system",
            "read through a chapter on economic incentives for NFTs",
        ],
    )

    checkpoint = MissionSlice(
        label="checkpoint",
        options=[
            "record a 60-second voice memo describing one new insight",
            "post your progress in a private project log",
            "schedule a short follow-up reminder for tomorrow",
            "review the last three commits and mention what changed",
        ],
    )

    micro_challenge = MissionSlice(
        label="micro_challenge",
        options=[
            "draw a dependency sketch on a napkin",
            "write a 2-line haiku about AI safety",
            "compose a quick twitter thread outline for the idea",
            "turn a cursed bug into a 5-word lesson label",
        ],
    )

    return {
        focus.label: pick_slice(focus),
        checkpoint.label: pick_slice(checkpoint),
        micro_challenge.label: pick_slice(micro_challenge),
    }


def serialize_mission(mission: Dict[str, str]) -> str:
    """Create a human-friendly output that can later be piped to a web UI."""
    return "\n".join(f"{key.title().replace('_', ' ')}: {value}" for key, value in mission.items())


def main() -> None:
    mission = build_mission()
    print(serialize_mission(mission))


if __name__ == "__main__":
    main()
