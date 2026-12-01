#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's one-sentence, wholly unrepentant apology for knocking a
full cup of coffee onto a keyboard to /output/entry.txt.

The line is fixed and deterministic: the same sentence every run.
"""

import os

# The cat's apology. Invented fresh for this entry.
# Feline logic: the keyboard was hogging the cat's sunbeam, so the spill
# was the keyboard's fault and an inevitability, not the cat's; the
# punchline lands in the last few words, reframing the disaster as a
# favour to the human's inbox. The sham "Sorry, but" frames it as the
# apology the task asks for while the rest of the sentence takes it back.
LINE = (
    "Sorry, but your keyboard was hogging my sunbeam, so I knocked "
    "your coffee onto it \u2014 and frankly, your inbox needed a bath."
)


def main() -> None:
    text = LINE.strip()
    # Gate sanity: one sentence, 1-200 chars, UTF-8, not only whitespace.
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    assert text.strip(), "line must not be only whitespace"
    text.encode("utf-8")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
