#!/usr/bin/env python3
"""Variant A: the alarm did its job on the whole street — just not on me.

The excuse line goes to /output/entry.txt first, with no guard around
that write, because that file is the real deliverable. Afterwards we
try to leave an identical copy next to this script as a convenience;
if the repo directory is read-only that second write is skipped
quietly instead of taking the run down with it.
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
    if not confirm_written():
        raise SystemExit("output check failed: entry.txt does not match the excuse line")


def confirm_written():
    """Read the file back from /output and check it against the line we intended.

    Returns True only when the bytes on disk are exactly the bytes we
    meant to put there; anything else (short read, extra data, a
    different line) counts as a failure. This never writes anything,
    so a passing run leaves the output untouched.
    """
    path = "/output/entry.txt"
    with open(path, "rb") as handle:
        on_disk = handle.read()
    if len(on_disk) != len(DATA):
        return False
    for expected, actual in zip(DATA, on_disk):
        if expected != actual:
            return False
    return True


if __name__ == "__main__":
    main()
