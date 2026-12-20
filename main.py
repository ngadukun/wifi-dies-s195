#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

A make.fun bounty entry: exactly one funny sentence describing the
backup plan for the moment the home Wi-Fi dies completely. The joke
leans on the horror of a family forced back into face-to-face
conversation, framed as an emergency candlelit meeting.
"""

import os
import sys
from pathlib import Path

OUTPUT_NAME = "entry.txt"

# The entry itself. Drafting notes that shaped it:
# - one sentence only, so the punchline has to arrive inside it;
# - no links, account names, personal details, or file references;
# - a scene anyone can picture (candles, family, forced small talk)
#   beats a generic "I go outside" shrug;
# - the 1997 tag dates the dread without needing any explanation.
ENTRY = (
    "When the Wi-Fi dies, I call a candlelit family meeting where we "
    "discover, horrified, that we actually have to talk to each other "
    "like it is 1997."
)

# A repeatable joke should survive being quoted cold, so the line
# names the disaster, the ritual, and the dread in one breath and
# leaves nothing that needs a footnote.


def check_entry(text: str) -> list[str]:
    """Return a list of rule violations; empty means the line is clean."""
    problems: list[str] = []
    if "\n" in text.strip():
        problems.append("entry must be a single line")
    # Count sentence-ending punctuation; exactly one full stop, at the end.
    stops = [ch for ch in text if ch in ".!?"]
    if stops != ["."]:
        problems.append("entry must be exactly one sentence ending in '.'")
    if "http" in text.lower() or "@" in text:
        problems.append("entry must carry no links or account names")
    if len(text) < 40:
        problems.append("entry is too thin to land a joke")
    return problems


def output_directory() -> Path:
    """Where the graded file goes: MAKEFUN_OUTPUT_DIR, else script dir."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def main() -> int:
    problems = check_entry(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / OUTPUT_NAME
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
