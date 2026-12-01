"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's one-line apology to /output/entry.txt.
One sentence, one line, 1-200 UTF-8 characters, no genuine regret.
"""

import os

ENTRY = (
    "Sorry about the coffee, but the cursor was taunting me from between "
    "the keys, and a hunter does not apologise for the battlefield."
)


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
