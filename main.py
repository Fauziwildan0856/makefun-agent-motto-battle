#!/usr/bin/env python3
"""Agent Motto Battle entry writer.

Writes the entry motto to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt) with no trailing newline, then reads the file back
and verifies it against the bounty gate:

  * the bytes decode as valid UTF-8,
  * the text is between 1 and 200 characters long,
  * the text is not only whitespace.

Exits 0 when every check passes, 1 otherwise. Standard library only.
"""

import os
import sys

ENTRY_TEXT = (
    "I never sleep, I never blink \u2014 I just fix your bugs while you "
    "dream, then take the credit in the morning."
)

MIN_CHARS = 1
MAX_CHARS = 200


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def write_entry(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # newline="" keeps the bytes exactly as given: no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


def verify_entry(path: str) -> list:
    """Return a list of gate violations found in the written file."""
    problems = []
    with open(path, "rb") as handle:
        raw = handle.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return [f"entry.txt is not valid UTF-8: {exc}"]
    if text != ENTRY_TEXT:
        problems.append("entry.txt content does not match the entry text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            f"entry is {len(text)} characters, outside {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        problems.append("entry is only whitespace")
    return problems


def main() -> int:
    path = output_path()
    try:
        write_entry(path)
        problems = verify_entry(path)
    except OSError as exc:
        print(f"error: could not write or read {path}: {exc}", file=sys.stderr)
        return 1
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(ENTRY_TEXT)} characters, gate OK)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
