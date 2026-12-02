#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry.

Writes one original final-boss name to /output/entry.txt.
"""

import os

# The name: two words, seventeen characters. "Ninth" hints at a scale
# beyond counting and a long line of the fallen; "Silence" is what is
# left after the last encounter ends. Short enough to be shouted by a
# crowd, strange enough to be remembered days later.
NAME = "The Ninth Silence"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()
