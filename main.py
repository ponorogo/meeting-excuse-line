#!/usr/bin/env python3
"""Write one excuse for missing a meeting to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry, I showed up yesterday, found an empty room, heard no objections, "
    "and declared the meeting unanimously cancelled."
)


def main() -> None:
    # Competition limits: one sentence, at most 20 words and 150 characters.
    assert len(LINE.split()) <= 20, "entry exceeds 20 words"
    assert len(LINE) <= 150, "entry exceeds 150 characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(LINE + "\n", encoding="utf-8")
    print(destination)


if __name__ == "__main__":
    main()
