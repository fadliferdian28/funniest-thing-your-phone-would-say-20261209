#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes one line — the funniest thing a phone would say if it could talk —
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Stdlib only. No temp files, no staging, no network. The entry is a single
constant: one joke, one voice — the phone, defending itself against an
owner who blames it for mornings it did not cause.
"""

import os

ENTRY = "You set 47 alarms, snoozed every single one, and still blamed me for being late \u2014 I rang, you just hate mornings."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
