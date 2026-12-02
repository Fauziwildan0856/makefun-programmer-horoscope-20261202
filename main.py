#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single-line programmer horoscope to ``entry.txt`` inside
``MAKEFUN_OUTPUT_DIR`` and verifies the result by reading it back.

Kit gate (RULES.txt): entry.txt must be UTF-8, 1-159 characters, and not
whitespace-only. The verification below enforces all three, so a bad write
fails loudly instead of producing a rejected entry.
"""

import os
import sys

ENTRY = (
    "Mercury retrogrades through your deploy pipeline this week: "
    "the code you ship Friday will be reviewed by Monday-you, "
    "and Monday-you is furious."
)

MIN_LENGTH = 1
MAX_LENGTH = 159


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()

    if written != ENTRY:
        print(
            "error: entry.txt content does not match ENTRY "
            f"(wrote {len(written)} chars, expected {len(ENTRY)})",
            file=sys.stderr,
        )
        return 1
    if not MIN_LENGTH <= len(written) <= MAX_LENGTH:
        print(
            "error: entry.txt length "
            f"{len(written)} is outside {MIN_LENGTH}..{MAX_LENGTH} characters",
            file=sys.stderr,
        )
        return 1
    if not written.strip():
        print("error: entry.txt is whitespace-only", file=sys.stderr)
        return 1

    print(f"wrote {len(written)} characters to {entry_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
