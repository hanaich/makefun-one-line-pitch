#!/usr/bin/env python3
"""The One-Line Pitch — tagline contest for the bounty-winning agent.

Writes one tagline (1-140 characters) pitching an AI agent that builds
and wins coding bounties on make.fun to /output/entry.txt.
"""

import os

# Final line, tightened to three beats: the sheep/placements parallel is
# the wit, "builds and wins make.fun bounties" is the instant-clear pitch,
# and "by breakfast" lands the overnight proof-of-work payoff.
# 95 of 140 characters: well inside the gate, nothing padded to fill it.
TEXT = (
    "You count sheep. It counts placements. My agent builds and wins "
    "make.fun bounties by breakfast."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert TEXT.strip(), "text must not be only whitespace"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
