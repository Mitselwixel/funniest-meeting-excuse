#!/usr/bin/env python3
"""Write one boss-ready excuse for a completely forgotten meeting.

Joke mechanics: the setup is honest and tiny — a calendar reminder and a
confident nod. The turn reframes that nod as a bureaucratic act: the brain
filed the gesture under "attendance", so the employee showed up in the one
way that helps nobody. The punchline lands on the final word, "attendance",
which sounds like a form being stamped. No traffic, no alarm clock, no
elaborate lie a boss would have to pretend to believe — just a confession
with a clerical error inside it.
"""

import os
import stat
import sys

EXCUSE = (
    "Sorry, my calendar reminded me, I nodded confidently, and my "
    "brain apparently counted that nod as attendance."
)

MAX_WORDS = 20
MAX_CHARS = 150


def check(line: str) -> None:
    """Fail loudly if the line ever drifts outside the bounty limits."""
    words = line.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise SystemExit(f"excuse has {len(words)} words, limit is {MAX_WORDS}")
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"excuse has {len(line)} chars, limit is {MAX_CHARS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("excuse must be exactly one sentence ending in a period")
    if "\n" in line or line != line.strip():
        raise SystemExit("excuse must be a single trimmed line")


def main() -> int:
    check(EXCUSE)
    destination = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent, exist_ok=True)
    previous_umask = os.umask(0o022)
    try:
        with open(destination, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(EXCUSE + "\n")
    finally:
        os.umask(previous_umask)
    os.chmod(destination, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
