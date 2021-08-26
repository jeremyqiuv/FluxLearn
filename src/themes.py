"""Simple catalog of study theme blurbs for the CLI."""

from typing import Dict

THEME_HINTS: Dict[str, str] = {
    "web3": "Lean into smart-contract sketches and decentralization rituals.",
    "bot": "Add automation flavor by tracing how a helper bot would surface the update.",
    "ai": "Look for safety or alignment hooks inside the mission labels.",
    "bot+ai": "Mix automation with alignment notes and call it a hybrid sprint.",
}


def describe_theme(theme_name: str) -> str:
    """Return a note that explains the requested theme."""
    return THEME_HINTS.get(theme_name, "")
