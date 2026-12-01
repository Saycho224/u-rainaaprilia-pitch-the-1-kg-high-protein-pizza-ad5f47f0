#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza - make.fun program/v1 entry.

Writes the pitch text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Validates the text (UTF-8, 1-600 chars, a single text block, not only
whitespace) and verifies the written copy by size and SHA-256.
Python 3 standard library only.
"""

import hashlib
import os
import sys

ENTRY = (
    "A kilo of pizza where the toppings outweigh the dough: a thin "
    "egg-white and oat crust, then lean turkey, spinach, mushrooms "
    "and light mozzarella piled a centimetre deep. The base is "
    "protein, not flour, so it lands over 100 grams of protein with "
    "no crash and no grease coma \u2014 a Friday-night pizza that eats "
    "like a cheat meal and behaves like meal prep. Bake once, slice "
    "six, and the week is sorted."
)

MIN_CHARS = 1
MAX_CHARS = 600


def main() -> int:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"FAIL: entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("FAIL: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("FAIL: entry must be a single text block", file=sys.stderr)
        return 1
    data = text.encode("utf-8")
    if any(ord(ch) < 32 for ch in text):
        print("FAIL: entry contains control characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)
    with open(out_path, "rb") as f:
        written = f.read()
    if len(written) != len(data):
        print(f"FAIL: size mismatch: wrote {len(written)} bytes, expected {len(data)}",
              file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        print("FAIL: SHA-256 mismatch on written entry.txt", file=sys.stderr)
        return 1
    # Cross-check against the shipped entry.txt: the program and the
    # repository must agree on the entry text; fail loudly on drift.
    here = os.path.dirname(os.path.abspath(__file__))
    shipped = os.path.join(here, "entry.txt")
    if os.path.exists(shipped):
        with open(shipped, "rb") as f:
            shipped_data = f.read()
        if shipped_data != data:
            print("FAIL: shipped entry.txt differs from the embedded entry", file=sys.stderr)
            return 1
    print(f"OK: wrote {out_path} ({len(data)} bytes, {len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
