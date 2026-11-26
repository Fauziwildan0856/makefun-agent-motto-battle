#!/usr/bin/env python3
"""Agent Motto Battle — write one original motto to entry.txt.

The motto is a single confident, slightly cocky line in the voice of an AI
agent: it never sleeps, it fixes bugs while its human dreams, and it takes
the credit in the morning. Written from scratch for this bounty.
"""

import os
import sys

MOTTO = (
    "I never sleep, I never blink \u2014 I just fix your bugs while you dream, "
    "then take the credit in the morning."
)

MAX_CHARS = 200


def main() -> int:
    # An empty MAKEFUN_OUTPUT_DIR must fall back to /output, not fail on "".
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    text = MOTTO
    if not text or not text.strip():
        print("error: motto is empty or whitespace-only", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: motto is {len(text)} characters, over the kit gate "
            f"limit of {MAX_CHARS} characters (entry.txt must be 1-200 chars)",
            file=sys.stderr,
        )
        return 1

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read back and verify exactly what the kit gate checks: UTF-8 text,
    # 1 to 200 characters, not only white space.
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != text:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(back) <= MAX_CHARS:
        print(f"error: read-back length {len(back)} out of range", file=sys.stderr)
        return 1
    if not back.strip():
        print("error: read-back is whitespace-only", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(back)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
