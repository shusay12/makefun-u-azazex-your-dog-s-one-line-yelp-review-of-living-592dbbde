#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single-line Yelp-style review, from the dog's point of view,
to /output/entry.txt. The file holds exactly the review line, with no
trailing newline, so the gated character count is the review itself.
Deterministic: no network, no randomness, no environment reads,
standard library only.
"""

import os

REVIEW = (
    "\u2605\u2605\u2605\u2605\u2606 The man apologises to the vacuum when it "
    "bumps his foot, but never to me for the bath. "
    "Still, the toast is warm. I stay."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
