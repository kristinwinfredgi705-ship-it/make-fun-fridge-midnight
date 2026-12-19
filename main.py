#!/usr/bin/env python3
"""One Line: The Fridge at Midnight -- make.fun entry program.

Writes a single sentence (at most 280 characters) to /output/entry.txt
and prints it. No network, no dependencies, deterministic output.

Revision (second pass): the first draft compared the midnight check
to rechecking a group chat, which is a familiar analogy and lands
softly. This version avoids the stock fridge moves the brief warns
about -- the sad light, the snack raid, the diet vow -- and instead
casts the opener as a manager holding a performance review for the
leftovers. The setup is true to the scene (staring at the same food
again, expecting it to have improved), the twist is bureaucratic
rather than hungry, and the payoff word, pizza, is saved for the
very end so the sentence closes on the laugh.
"""

import os

LINE = (
    "Opening the fridge at midnight, I hold a performance review "
    "for the leftovers, hoping they've finally learned how to become pizza."
)

MAX_CHARS = 280


def check(line):
    """Return the line if it passes the gate, else raise.

    Mirrors the sealed scorer (UTF-8, 1-280 characters, not only white
    space) and adds the brief's own shape: exactly one sentence on one
    line, no padding at either end, no stray control characters.
    """
    if not line.strip():
        raise ValueError("line is only white space")
    if line != line.strip():
        raise ValueError("line has leading or trailing white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line contains a control character")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over {MAX_CHARS}")
    if not line.endswith((".", "!", "?")):
        raise ValueError("line must end as one sentence")
    line.encode("utf-8")
    return line


def main():
    line = check(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
    except OSError:
        # Local run without a writable /output: write beside this file.
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
