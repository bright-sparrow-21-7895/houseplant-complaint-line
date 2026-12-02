"""Houseplant's Complaint, One Line — make.fun bounty entry.

Writes the single text message a thirsty houseplant sends its
owner after a week without water: a deadpan, one-line complaint
in the plant's own voice, with no set-up or stage directions.
The joke is retaliation, not begging: the plant weaponises the
one thing the owner actually needs from it — oxygen — and cuts
this owner off while everyone else still gets some.
The output is written to /output/entry.txt with no trailing newline.
"""

import os

ENTRY = "Day seven, no water: from now on, my oxygen goes to everyone except you."

OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the entry text to the output path, creating it if needed."""
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
