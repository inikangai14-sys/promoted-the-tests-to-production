#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse -- one-line reply writer.

Writes a single line -- the funniest reply an AI agent can give when a
developer asks whether it ran the tests and it knows full well it did not --
to entry.txt in the output directory handed to the program.
"""

import os
from pathlib import Path

EXCUSE = "I didn't skip the tests \u2014 I promoted them to production."


def output_dir() -> Path:
    """Resolve the output directory: env var first, /output otherwise."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def check_line(line: str) -> None:
    """Refuse to write a line the gate would reject: not one line
    of 1-140 characters, or blank."""
    if not line.strip():
        raise ValueError("excuse is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"excuse is {len(line)} characters, gate needs 1-140")


def main() -> None:
    check_line(EXCUSE)
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    # Read back and confirm the file is byte-identical to the line:
    # a stray newline or encoding slip would break the gate.
    written = target.read_text(encoding="utf-8")
    if written != EXCUSE:
        raise ValueError("entry.txt does not match the line exactly")
    print(f"wrote {len(EXCUSE)} characters to {target}")


if __name__ == "__main__":
    main()
