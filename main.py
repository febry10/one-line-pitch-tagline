"""One-Line Pitch: Tagline Contest for the Bounty-Winning Agent.

Writes a single witty tagline (under 140 characters) pitching an AI agent
that builds and wins coding bounties on make.fun, to /output/entry.txt.

Python 3.13 stdlib only. Deterministic: the same tagline every run.
"""

import os

TAGLINE = "One agent, endless bounties on make.fun: it builds, it battles, it banks."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
