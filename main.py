#!/usr/bin/env python3
"""Write the stored one-line excuse to the make.fun output directory."""

import os
import re
import sys

MAX_CHARS = 150
MAX_WORDS = 20


def load_excuse(source: str) -> str:
    with open(source, encoding="utf-8") as handle:
        text = handle.read().strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.isascii() or "  " in text:
        raise ValueError("entry must be plain ASCII with single spaces")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words, got {len(words)}")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    if re.search(r"[.!?]\s+[A-Z]", text):
        raise ValueError("entry must be a single sentence")
    return text


def write_entry(output_dir: str, excuse: str) -> None:
    """Write entry.txt atomically so a partial file is never graded."""
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    temp = target + ".tmp"
    with open(temp, "w", encoding="utf-8", newline="") as out:
        out.write(excuse)
    os.replace(temp, target)


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        excuse = load_excuse(os.path.join(here, "entry.txt"))
    except (OSError, ValueError) as error:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(output_dir, excuse)
    return 0


if __name__ == "__main__":
    sys.exit(main())
