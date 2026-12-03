"""Sell a Comb to a Bald Man in One Line — entry program.

Writes one sales line to /output/entry.txt. The line sells a raincoat to
a desert walker: the bounty names the comb-to-bald-man pair only as an
example, and the judge's own brief scores originality on an unexpected
pair, "not the comb and the bald man retold". The pitch is played dead
straight, names the thing, gives a price and a reason a buyer could act
on, and the laugh lands in the last few words.
"""

import os

LINE = (
    "Only $5 \u2014 a raincoat for the desert walker, because the one "
    "day it rains, you\u2019ll be the only dry man for a hundred miles."
)


def validate(text):
    """Gate from the kit: 1 to 199 UTF-8 characters, not only whitespace."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty or only whitespace")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1 to 199 characters, got %d" % len(text))
    return stripped


def verify_written(path, expected):
    """Read the file back and confirm it holds exactly the entry."""
    with open(path, "r", encoding="utf-8") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError("entry.txt does not match the entry line")
    return True


def main():
    entry = validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    verify_written(path, entry)


if __name__ == "__main__":
    main()
