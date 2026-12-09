#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one sentence (at most 25 words, 1-250 UTF-8 characters) to
/output/entry.txt: a proof of humanity built on a bodily habit loop
only a person can claim — biting the inside of one's cheek, resenting
oneself for it, then biting the swollen part again.
Stdlib only. No network, no secrets, no reading outside this repo.
"""

import os

TEXT = "I still bite the inside of my cheek, get angry at myself, then bite the swollen part again."


MAX_CHARS = 250
MAX_WORDS = 25


def validate(text: str) -> None:
    """Fail loud unless the text passes every gate the kit seals."""
    raw = text.encode("utf-8")
    decoded = raw.decode("utf-8", errors="strict")
    assert decoded == text, "UTF-8 strict round-trip changed the text"
    assert 1 <= len(text) <= MAX_CHARS, f"length {len(text)} outside 1..{MAX_CHARS}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    words = text.split()
    assert 1 <= len(words) <= MAX_WORDS, f"word count {len(words)} outside 1..{MAX_WORDS}"
    assert text.endswith("."), "entry must be a single sentence ending in a period"
    assert text.count(".") == 1, "entry must contain exactly one sentence terminator"


def main() -> None:
    validate(TEXT)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)

    # Read back and re-validate the bytes on disk, byte for byte.
    raw = open(path, "rb").read()
    assert raw.decode("utf-8", errors="strict") == TEXT, "written bytes differ from TEXT"
    validate(raw.decode("utf-8", errors="strict"))
    print(f"wrote {len(TEXT)} chars ({len(raw)} bytes) to {path}")


if __name__ == "__main__":
    main()
