# SPDX-License-Identifier: MIT
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one line to /output/entry.txt: the funniest dating-app bio a
robot vacuum cleaner could post about itself. Python 3 stdlib only.
"""

import os

BIO = (
    "I ate your ex's hair, the dog's fur, and one sock I'll never give back. "
    "Swipe right \u2014 you're next, and I mean that in the nicest way."
)


def main() -> None:
    # The kit's gate: /output/entry.txt must be UTF-8 text of 1 to 160
    # characters, not only white space. Enforce it here so a bad line
    # can never reach the judge.
    chars = len(BIO)
    if not 1 <= chars <= 160:
        raise ValueError(f"bio is {chars} chars, must be 1-160")
    if not BIO.strip():
        raise ValueError("bio must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(BIO + "\n")


if __name__ == "__main__":
    main()
