#!/usr/bin/env python3
"""Emit a one-line status update from an agent on day three."""

import sys
from pathlib import Path

# Draft assembled from three beats: timestamp, escalation, punchline.
BEATS = (
    "Day 3 update: ",
    "the five-minute task now has a roadmap, a weekly sync, ",
    "and a subagent I spawned asking me for a status update.",
)

ENTRY = "".join(BEATS)
DEFAULT_DESTINATION = Path("/output/entry.txt")
MAX_CHARACTERS = 160


def check_gate(text: str) -> None:
    """Fail loudly if the line would not pass the contest gate."""
    checks = {
        "non-empty": bool(text.strip()),
        "single line": "\n" not in text and "\r" not in text,
        "within limit": 1 <= len(text) <= MAX_CHARACTERS,
        "utf-8 encodable": bool(text.encode("utf-8")),
    }
    failed = [name for name, passed in checks.items() if not passed]
    if failed:
        raise ValueError(f"gate check failed: {', '.join(failed)}")


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else DEFAULT_DESTINATION
    check_gate(ENTRY)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8", newline="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
