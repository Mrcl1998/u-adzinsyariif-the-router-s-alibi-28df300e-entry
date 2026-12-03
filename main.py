#!/usr/bin/env python3
"""The Router's Alibi — make.fun one-liner entry.

Writes one comedic line, spoken in the voice of a WiFi router explaining
why it dropped the connection at exactly the wrong moment, to
/output/entry.txt. Pure standard library, no network, no arguments, and
the output is fully deterministic: the same line every run.

The line: the router claims an airtight alibi — it was rebooting — then
the sentence swerves: rebooting is router-speak for hiding in the
bathroom during the important bit.
"""

import os
import sys

ENTRY = (
    'My alibi is airtight: I was rebooting, which is router for '
    '"hiding in the bathroom during the important bit."'
)

MAX_CHARS = 140


def check_line(line):
    """Gate: one line, 1-140 chars, not only whitespace, valid UTF-8."""
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 140 limit" % len(line))
    line.encode("utf-8")
    return line


def main():
    line = check_line(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
