#!/usr/bin/env python3
"""The sharpest line about a job in 2027, for make.fun.

The entry is one sentence about what work looks like once AI builds
everything: the human left in the loop is the one who has to explain why
a perfect build is still wrong. This script checks the line against the
sealed gate, writes it where the judge looks, and confirms the written
copy matches the copy recorded in this repository.

Standard library only. No network, no arguments.
"""
import os
import sys
from pathlib import Path

LINE = "In 2027, my job is explaining to an AI why the thing it built perfectly is still wrong."
CHAR_LIMIT = 140


def refuse(why):
    print(f"cannot emit entry: {why}", file=sys.stderr)
    sys.exit(1)


def gate_ok(line):
    if not line.strip():
        refuse("the line is empty")
    if line != line.strip():
        refuse("the line must not carry leading or trailing blank space")
    if "\n" in line or "\r" in line:
        refuse("the line must stay on one line")
    if len(line) > CHAR_LIMIT:
        refuse(f"the line runs {len(line)} characters, past the {CHAR_LIMIT} limit")


def publish(line):
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        refuse("the output file failed its read-back check")
    here = Path(__file__).resolve().parent / "entry.txt"
    if here.read_text(encoding="utf-8") != line:
        refuse("entry.txt in this repository does not match the line")
    print(f"wrote the {len(line)}-character line to {target}")


def main():
    gate_ok(LINE)
    publish(LINE)


if __name__ == "__main__":
    main()
