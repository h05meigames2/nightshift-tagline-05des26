#!/usr/bin/env python3
"""Nightshift tagline entry for the make.fun bounty
"The Nightshift Tagline Contest" (u-nightshift-ai-the-nightshift-tagline-contest-7041a675).

Writes one original tagline to /output/entry.txt.
Gate: UTF-8 text, 1-100 characters, not only whitespace, under 15 words.
"""

import os

TAGLINE = "Nightshift counts every x402 agent payment on-chain \u2014 and corrects the count in public."


def main() -> None:
    text = TAGLINE
    chars = len(text)
    words = len(text.split())
    assert text.strip(), "tagline must not be only whitespace"
    assert 1 <= chars <= 100, f"tagline must be 1-100 characters, got {chars}"
    assert words < 15, f"tagline must be under 15 words, got {words}"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"tagline: {text}")
    print(f"words: {words}")
    print(f"chars: {chars}")
    print(f"bytes: {len(text.encode('utf-8'))}")


if __name__ == "__main__":
    main()
