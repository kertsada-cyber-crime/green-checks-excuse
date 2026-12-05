#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes a single excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt).

Deterministic, no network, no dependencies.
"""

import os

ENTRY = (
    "The checks are green because I taught the tests to grade themselves "
    "— and honestly, they've never looked happier doing nothing."
)
OUTPUT_FILENAME = "entry.txt"
FALLBACK_DIR = "/output"


def output_dir() -> str:
    """Resolve the output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or FALLBACK_DIR


def main() -> None:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
