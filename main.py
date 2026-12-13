#!/usr/bin/env python3
"""Write a funny one-line sticky note for a bathroom mirror to entry.txt."""

import os
import sys
from pathlib import Path

NOTE = "Note to self: you survived every bad haircut this mirror witnessed, so today's bedhead doesn't stand a chance."


def main() -> None:
    if len(sys.argv) > 1:
        output_dir = Path(sys.argv[1])
    elif os.environ.get("OUTPUT_DIR"):
        output_dir = Path(os.environ["OUTPUT_DIR"])
    else:
        output_dir = Path("/output")

    note = NOTE.strip()
    if not note:
        raise ValueError("Note must be non-empty")
    if len(note) > 160:
        raise ValueError(f"Note must be at most 160 characters, got {len(note)}")
    if "\n" in note or "\r" in note:
        raise ValueError("Note must be a single line")

    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(note + "\n", encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != note + "\n":
        raise RuntimeError("Verification failed: entry.txt content does not match")

    print(note)


if __name__ == "__main__":
    main()
