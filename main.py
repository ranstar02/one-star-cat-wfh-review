#!/usr/bin/env python3
"""one-star-cat-wfh-review: write the cat's one-star review to /output/entry.txt.

Deterministic: no randomness, no network, no secrets. The program writes
exactly one line (115 characters) and nothing else:

    One star. He stole my warm laptop for meetings, then blamed my paws
    for his typos. I live here — he just pays rent.

A deadpan one-star review from a cat about its human's WFH setup: the
human stole the cat's warm laptop for meetings, then blamed the cat's
paws for his typos — and the cat closes with the punchline that it lives
here and the human just pays rent. The line is also validated to hold
18–26 words, matching the brief's "roughly 20 words".
"""

import os

LINE = "One star. He stole my warm laptop for meetings, then blamed my paws for his typos. I live here — he just pays rent."

DEFAULT_OUTPUT = "/output/entry.txt"


def main():
    line = LINE
    if not line or not line.strip():
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 130:
        raise ValueError("line must be 1-130 characters, got %d" % len(line))
    words = line.split()
    if not 18 <= len(words) <= 26:
        raise ValueError("line must be 18-26 words, got %d" % len(words))

    out_path = os.environ.get("CAT_REVIEW_OUTPUT", DEFAULT_OUTPUT)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)

    # Read back and verify the file holds exactly the line we intended.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("verification failed: file content differs from LINE")
    if "\n" in written or "\r" in written:
        raise ValueError("verification failed: file is not a single line")

    print("%d characters" % len(line))
    print(line)


if __name__ == "__main__":
    main()
