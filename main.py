#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry.

Writes one deadpan single-line excuse for breaking production to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic,
stdlib only, no network, no input files.
"""

import os
import shutil
import sys

EXCUSE = (
    "The 3 a.m. migration ran twice, so the database has two copies "
    "of the truth and production is down while they argue over which "
    "is real."
)


def clear_output_dir(path: str) -> None:
    """Remove only the CONTENTS of the output dir, never the dir itself.

    The grader may run with a root-owned output dir inside a sticky
    parent, where deleting the dir itself fails with EPERM.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or os.path.isfile(target):
            os.unlink(target)
        elif os.path.isdir(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    clear_output_dir(out_dir)
    entry_path = os.path.join(out_dir, "entry.txt")
    data = EXCUSE.encode("utf-8")
    with open(entry_path, "wb") as fh:
        fh.write(data)
    # Read back and verify: the file must hold exactly these bytes, no
    # trailing newline, so byte count == character count.
    with open(entry_path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("entry.txt verification failed", file=sys.stderr)
        return 1
    if not 1 <= len(EXCUSE) <= 180:
        print("excuse length out of gate (1-180 chars)", file=sys.stderr)
        return 1
    # The gate is a single line: refuse any line break or stray
    # whitespace that would split the excuse or pad the count.
    if "\n" in EXCUSE or "\r" in EXCUSE or EXCUSE != EXCUSE.strip():
        print("excuse is not one clean line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
