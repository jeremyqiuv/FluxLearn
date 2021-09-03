"""Simple CLI to drive AuroraStudyCompanion."""

import argparse
import random
from pathlib import Path
from typing import Optional, Sequence

from src.logbook import MissionLog
from src.mission_generator import build_mission, serialize_mission
from src.serialization import dump_mission
from src.themes import describe_theme


def parse_args(argv: Optional[Sequence[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="aurora-study",
        description="Print one or more randomized study missions.",
    )
    parser.add_argument(
        "-n",
        "--count",
        type=int,
        default=1,
        help="How many missions to emit in one run.",
    )
    parser.add_argument(
        "--note",
        default="",
        help="Optional note describing the run (gets logged).",
    )
    parser.add_argument("--seed", type=int, help="Seed randomness for reproducible runs.")
    parser.add_argument("--theme", help="Optional theme label for this session.")
    parser.add_argument(
        "-e",
        "--export",
        type=Path,
        help="Append mission JSON to the provided path.",
    )
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> None:
    args = parse_args(argv)

    if args.seed is not None:
        random.seed(args.seed)

    if args.theme:
        description = describe_theme(args.theme)
        hint = description or "No special details for that tag, keeping it loose."
        print(f"[theme {args.theme}] {hint}", end="\n\n")

    log = MissionLog()
    for index in range(args.count):
        mission = build_mission()
        log.log(mission, note=args.note or f"drift #{index + 1}")
        print(serialize_mission(mission))
        if args.export:
            dump_mission(mission, args.export)
        if index != args.count - 1:
            print("-" * 32)

    print()
    print(log.latest_summary())


if __name__ == "__main__":
    main()
