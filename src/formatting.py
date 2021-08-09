"""Text helpers for smiling mission output."""


def humanize_label(label: str) -> str:
    """Turn snake case keys into readable prompts."""
    return label.replace("_", " ").title()


def format_entry(label: str, value: str) -> str:
    """Build a single mission line with a label."""
    return f"{humanize_label(label)}: {value}"
