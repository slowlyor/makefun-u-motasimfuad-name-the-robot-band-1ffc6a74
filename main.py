#!/usr/bin/env python3
"""Name the Robot Band - make.fun entry (program/v1).

Writes one funny robot band name plus a few words on its hit song to
/output/entry.txt. Deterministic, standard library only, no network use.
"""

import os

ENTRY = 'The Roombas \u2014 hit single "Suck It Up", live from under your couch.'
# Band name: Roombas are robot vacuums. Song title "Suck It Up" is the
# double joke (vacuuming + "toughen up"), and the couch line lands the
# second laugh while fitting the band.

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts every character in the file.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
