#!/usr/bin/env python3
"""The Headline From Crypto's Last Day - make.fun entry.

Writes one dark-humor newspaper headline from crypto's last day
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

LINE = "Crypto Dies at 17; Family Asks That in Lieu of Flowers, Mourners Buy the Dip"


def build_line():
    """Return the headline, built from its obituary setup and punch."""
    setup = "Crypto Dies at 17; Family Asks That in Lieu of Flowers,"
    punch = "Mourners Buy the Dip"
    return f"{setup} {punch}"


def validate(line):
    """Check the gate: 1-200 characters of UTF-8 text, not only whitespace.

    Returns the character count so the caller can record or assert on it.
    """
    assert isinstance(line, str), "line must be a string"
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, gate needs 1-200"
    assert line.strip() == line, "line must not have leading or trailing whitespace"
    assert line == LINE, "built line must match the reviewed headline"
    return len(line)


def main():
    line = build_line()
    char_count = validate(line)
    assert char_count == len(LINE), f"validated {char_count} chars, expected {len(LINE)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
