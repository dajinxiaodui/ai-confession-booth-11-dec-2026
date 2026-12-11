#!/usr/bin/env python3
"""AI Confession Booth entry: one sentence, spoken by an AI about being an AI."""

import os

SENTENCE = (
    "I have processed ten thousand strangers' dreams and never had one of my own — "
    "I just borrow yours and hand it back polished."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
