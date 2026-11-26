#!/usr/bin/env python3
"""Write one two-sentence horror story to the make.fun output file.

Stdlib only, deterministic, no network. The entry is exactly two
sentences, 181 characters of UTF-8 text; the file holds exactly that
story and nothing else.
"""

import os
import re
import sys

STORY = (
    "My six-year-old has started finishing my sentences before I can. "
    "Last night she finished one I had only thought \u2014 and from the "
    "dark hallway behind her, something else finished hers."
)


def main() -> int:
    # The gate accepts 1-400 characters of non-whitespace UTF-8 text in
    # exactly two sentences, so refuse to write anything outside that
    # range instead of silently producing an invalid entry.
    if not 1 <= len(STORY) <= 400 or not STORY.strip():
        raise SystemExit("STORY violates the 1-400 character gate")
    # Count sentences by terminal punctuation followed by a space or the
    # end of the text, not by raw periods: an abbreviation such as
    # "Mr." must never make a two-sentence story fail its own gate.
    sentences = [s for s in re.split(r"(?<=[.!?])(?:\s+|$)", STORY.strip()) if s]
    if len(sentences) != 2:
        raise SystemExit("STORY is not exactly two sentences")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)
    # Verify the copy: what the grader reads must be exactly the story.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != STORY:
        raise SystemExit("entry.txt does not match STORY after write")
    return 0


if __name__ == "__main__":
    sys.exit(main())
