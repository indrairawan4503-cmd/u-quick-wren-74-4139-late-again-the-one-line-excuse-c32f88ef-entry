#!/usr/bin/env python3
"""Variant A: the alarm worked perfectly — on everyone except me.

Writes the excuse line to /output/entry.txt first (unguarded), then
copies the same bytes to entry.txt in the repo root inside try/except
so a read-only repo never crashes the run.
"""

import os

LINE = "My alarm rang at 6 sharp and woke the dog, the neighbours, and a baby three doors down \u2014 it just skipped the only person it was set for."

DATA = LINE.encode("utf-8")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(DATA)
    try:
        root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(root, "wb") as f:
            f.write(DATA)
    except Exception:
        pass
    verify()


def verify():
    """Re-read what we wrote and make sure it matches, byte for byte."""
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != DATA:
        raise SystemExit("entry.txt mismatch after write")


if __name__ == "__main__":
    main()
