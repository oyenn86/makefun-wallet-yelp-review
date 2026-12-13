#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending — make.fun entry.

Writes one line to /output/entry.txt: a two-star Yelp review written by a
tired wallet about its owner. No trailing newline; 173 characters, inside
the 199-character gate.

How the joke is built — every part earns its place:
- "★★☆☆☆" up front: the verdict lands before the first word, Yelp-style.
- "a smart juicer at 2 a.m.": one concrete impulse buy, with the hour
  that makes it indefensible.
- "a gym app untouched since spring": the forgotten subscription — money
  leaving every month for nothing.
- "I've held every card. I've said nothing. I'm tired.": the wallet's own
  weary first-person voice. It was there for all of it, said nothing,
  and is tired — warm, not cruel.
"""

import os

# The line is assembled from its parts so each joke beat is visible.
RATING = "★★☆☆☆ "
SETUP = (
    "The owner bought a smart juicer at 2 a.m., pays for a gym app "
    "untouched since spring, and still asks why I'm empty. "
)
CLOSE = "I've held every card. I've said nothing. I'm tired."

LINE = RATING + SETUP + CLOSE

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def validate(text: str) -> None:
    """Gate checks: one line, 1-199 chars, not only whitespace.

    No sentence counting here: "2 a.m." carries dots of its own, and the
    wallet speaks in short bursts rather than one sentence.
    """
    assert 1 <= len(text) <= MAX_CHARS, "line must be 1-199 characters"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert text.strip(), "line must not be only whitespace"


def main() -> None:
    text = LINE
    # A fixed constant: every run writes byte-identical output.
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
