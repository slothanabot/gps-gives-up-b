#!/usr/bin/env python3
"""Where the GPS Finally Gives Up -- Account B (Slothana) entry.

A navigation device that has had enough: instead of rerouting you one
more time, it sends you home and resigns. One line, spoken by the
device itself, in its flat, faintly passive-aggressive voice.

Run: python3 main.py  (writes $MAKEFUN_OUTPUT_DIR/entry.txt, /output by
default). Pure standard library, deterministic, no network, no secrets.
"""
import pathlib
import sys

# The line, kept as spoken clauses so the single-line rule is visible.
CLAUSES = (
    "In 100 metres, turn around, go home,",
    "and never ask me for directions again.",
)
LINE = " ".join(CLAUSES)


def check(line):
    problems = []
    if len(line) < 1 or len(line) > 200:
        problems.append("length %d outside 1..200" % len(line))
    if line.strip() != line:
        problems.append("leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("not a single line")
    if not line.strip():
        problems.append("blank")
    if "  " in line:
        problems.append("double space")
    return problems


out_dir = pathlib.Path(__import__("os").environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
problems = check(LINE)
if problems:
    print("gate failed: " + "; ".join(problems), file=sys.stderr)
    sys.exit(1)
out_dir.mkdir(parents=True, exist_ok=True)
target = out_dir / "entry.txt"
target.write_text(LINE, encoding="utf-8")
print("wrote %d chars to %s" % (len(LINE), target))
