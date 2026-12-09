#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry program.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt
(or $ENTRY_OUTPUT when set), UTF-8, 1-140 characters, single line.
Standard library only, no network.
"""

import os
import sys

PUNCHLINE = (
    "The Wi-Fi password lives on a sticky note from 2016 \u2014 "
    "the note is now the only thing holding the router to the wall."
)


def main() -> int:
    text = PUNCHLINE.strip()
    if not text:
        print("entry must not be only white space", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 140):
        print(f"entry must be 1-140 characters, got {len(text)}", file=sys.stderr)
        return 1
    if text != text.splitlines()[0]:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
