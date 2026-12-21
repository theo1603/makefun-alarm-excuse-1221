#!/usr/bin/env python3
"""Write one short excuse for sleeping through an alarm.

Revision note: the first draft explained the whole false-awakening
("set my alarm for 7, then dreamed..."), which spent words on setup.
The final line starts at the alarm itself, keeps the believable
showered-and-commuted detail, and saves the punchline for the end:
the brain clocked in, the body never left bed.
"""

import os

LINE = (
    "Sorry, I heard my alarm, dreamed I got up, showered, and commuted. "
    "My brain clocked in without me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
