#!/usr/bin/env python3
"""Your Mom's Most Repeated Line -- make.fun entry (program/v1).

Writes exactly one line to /output/entry.txt: the sentence my mom has
repeated ten thousand times, word for word the way she says it.

The line is tied to one exact recurring moment -- the dinner call -- with
one exact detail only my mom would add: the dog gets the plate if you are
late. No greeting-card generic mom wisdom, just the threat every kid in
the house has heard at every age.
"""

import os

# The line. One sentence, single line, well under the 200-character gate.
# The em dash is how she says it: dinner's ready, beat, then the threat.
LINE = (
    "Dinner's ready \u2014 five more minutes and I'm giving your plate "
    "to the dog, and he'll appreciate it more than you do."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(line)}")

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {OUTPUT_PATH}: {len(line)} characters")


if __name__ == "__main__":
    main()
