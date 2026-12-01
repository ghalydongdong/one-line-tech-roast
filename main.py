#!/usr/bin/env python3
"""Entry for make.fun's "One-Line Tech Roast".

Writes the one-line roast to /output/entry.txt (the program/v1 grader
contract for this bounty). The line is 137 characters, inside the
brief's 1-160 character limit.
"""

import os

ENTRY = (
    "My AI assistant writes poetry, paints portraits and passes exams, "
    "yet still asks me to prove I am not a robot before it can do any "
    "of it."
)


def write_entry(out_dir: str = "/output") -> str:
    """Write ENTRY to <out_dir>/entry.txt and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
