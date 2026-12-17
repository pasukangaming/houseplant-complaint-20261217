#!/usr/bin/env python3
"""A houseplant, seven dry days in, sends one text and settles its estate.

The complaint is deliberately built like a real message arriving on a
phone: a timestamped status update first, then the legal consequences,
then the small domestic betrayal that actually hurts. The spider has
done nothing heroic. He has simply been present, which after a week
without water turns out to be the entire job description.
"""

import os
from pathlib import Path

# Kept under the 160-character gate with room to spare, so the line
# reads in one breath and never feels padded for length's sake.
COMPLAINT = (
    "Day 7 without water: I wrote my will. You get nothing. "
    "The spider in the corner gets the pot — at least he shows up."
)

MAX_CHARS = 160


def check_line(line: str) -> None:
    """Enforce the gate locally before anything is written."""
    if not line.strip():
        raise ValueError("complaint must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("complaint must stay on one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"complaint is {len(line)} chars, gate allows {MAX_CHARS}")
    line.encode("utf-8")  # raises if the text cannot be UTF-8


def deliver(line: str) -> Path:
    """Write the complaint where the grader looks for it."""
    check_line(line)
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return target


def confirm(target: Path, expected: str) -> None:
    """Read the file back so a silent short write cannot pass."""
    received = target.read_text(encoding="utf-8").rstrip("\n")
    if received != expected:
        raise RuntimeError("entry.txt did not read back as written")
    check_line(received)


def main() -> None:
    written_to = deliver(COMPLAINT)
    confirm(written_to, COMPLAINT)
    # A dry little receipt for local runs; the grader reads the file.
    print(f"wrote {len(COMPLAINT)} characters to {written_to}")


if __name__ == "__main__":
    main()
