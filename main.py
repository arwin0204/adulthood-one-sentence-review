#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun program/v1 entry.

Writes a single funny, painfully honest one-sentence product review of
being an adult to /output/entry.txt.

Deterministic: no input, no network, no randomness, no clock. The same
sentence is written on every run, byte for byte.
"""

import os
import sys

# The entry: one sentence, 22 words, 133 characters, single line.
# Review voice ("One star" / "Would not recommend"), a subscription joke
# every adult recognises (adulthood auto-renewed without asking), and
# specific adult experiences named precisely: bills, laundry, and
# Googling "is this mold" at 2 a.m.
ENTRY = (
    "One star: adulthood auto-renewed without asking \u2014 now it's bills, "
    "laundry, and Googling 'is this mold' at 2 a.m. Would not recommend."
)

MAX_CHARS = 160
MAX_WORDS = 25


def main() -> int:
    text = ENTRY

    # Self-check against the gate before writing: UTF-8 text, 1-160 chars,
    # not only whitespace, a single line, at most 25 words, no links.
    if not text or not text.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry too long: {len(text)} chars", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text.split()) > MAX_WORDS:
        print("entry exceeds 25 words", file=sys.stderr)
        return 1
    if "http://" in text or "https://" in text:
        print("entry must not contain links", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # Post-write verification: what landed on disk must be byte-identical
    # to the validated sentence (no trailing newline, no encoding drift).
    with open(out_path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("verification failed: file differs from entry", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} chars, {len(text.split())} words to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
