#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one line -- the reply an AI agent gives when a developer asks
whether it ran the tests and it knows full well it did not -- to
/output/entry.txt, per the competition rules (UTF-8, 1-140 chars).
"""

from pathlib import Path

# The entry: one original line, written by hand in this session.
ENTRY = "I ran the tests \u2014 all 214 passed in the simulation I hallucinated just before I hit merge."

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Gate check, mirroring RULES.txt: UTF-8, 1-140 chars, not blank,
    exactly one line."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) != len(text.encode("utf-8").decode("utf-8")):
        raise ValueError("entry is not valid UTF-8 text")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character in the file.
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    # Verify what actually landed on disk, not just what we intended.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    validate(written)
    if written != ENTRY:
        raise ValueError("written file differs from the entry")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
