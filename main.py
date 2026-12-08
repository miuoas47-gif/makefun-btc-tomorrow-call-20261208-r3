#!/usr/bin/env python3
"""Write the BTC Tomorrow entry text to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. No arguments, no network, no clock, no randomness.
Deterministic: the same entry text is written on every run.
"""

import os

ENTRY_TEXT = (
    "Bitcoin slides to $44,500 tomorrow: the Fed's 2:00 p.m. ET hike is "
    "already priced in, so the only surprise is a hawkish dot plot pointing "
    "to more 2027 hikes, lifting real yields and unwinding the leveraged "
    "longs piled in during the short-covering rebound from $40,800. The call "
    "is dead if BTC closes the day above $48,600."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
