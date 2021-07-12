from typing import Mapping, Sequence


"""Seed clusters used by the mission generator."""

MISSION_CLUSTERS: Mapping[str, Sequence[str]] = {
    "focus_topic": (
        "study the latest account abstraction proposals",
        "play with a tiny zk-dark mode web page",
        "map out the data flow for a decentralized auth system",
        "read through a chapter on economic incentives for NFTs",
    ),
    "checkpoint": (
        "record a 60-second voice memo describing one new insight",
        "post your progress in a private project log",
        "schedule a short follow-up reminder for tomorrow",
        "review the last three commits and mention what changed",
    ),
    "micro_challenge": (
        "draw a dependency sketch on a napkin",
        "write a 2-line haiku about AI safety",
        "compose a quick twitter thread outline for the idea",
        "turn a cursed bug into a 5-word lesson label",
    ),
}
