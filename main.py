#!/usr/bin/env python3
"""The Honest Excuse - a one-line make.fun entry.

Emits a single confession about a deadline that quietly slipped
past while its owner fussed over cosmetics instead of content.
"""

from pathlib import Path

ENTRY = (
    "Boss, Monday I renamed it final_v9, Tuesday I polished the title "
    "slide, Wednesday I dodged your 'quick call?'; page two never stood "
    "a chance."
)


def main() -> int:
    # The confession only lands if it stays a single breath: refuse to
    # ship anything that sprouts a second line or outgrows the limit.
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry must be one line of 1-280 characters")
    payload = ENTRY + "\n"
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(payload, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(payload, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
