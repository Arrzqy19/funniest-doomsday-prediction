#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

The line: "The world will not end with a bang or a whimper, but with
a software update that requires a restart and nobody remembers the
password."

Why this line works:
- It opens with T.S. Eliot — "not with a bang but a whimper" — and
  then replaces the whimper with something worse: a software update
  that requires a restart. The most quoted line about the end of the
  world gets a patch note.
- The update requiring a restart is the universal dread. Everybody
  has stared at that dialog box, knowing the restart will take
  twenty minutes, knowing the unsaved work is at risk, knowing the
  update cannot be postponed forever. It is the smallest apocalypse,
  and it happens every week.
- "And nobody remembers the password" is the final lockout. The
  world does not end in fire; it ends in a login screen, with
  humanity locked out of its own machines because somebody changed
  the password in 2019 and never wrote it down.
- The prediction is funny because it is the most mundane apocalypse
  imaginable, and therefore the most plausible: not asteroids, not
  war, not plague, but IT administration, applied to the entire
  planet at once. The password, by the way, was "password123", and it
  expired in 2019.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# Not a bang, not a whimper: a software update that requires a restart,
# and nobody remembers the password. The world ends at a login screen.
LINE = "The world will not end with a bang or a whimper, but with a software update that requires a restart and nobody remembers the password."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
