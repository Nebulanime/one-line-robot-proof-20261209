#!/usr/bin/env python3
"""One-line proof that the writer is human, not a robot.

Funniest "I'm Not a Robot" Proof Wins
(https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)

The entry is a single sentence of at most 25 words. The program validates
the line against the bounty rules (one sentence, within the word limit) and
writes it to /output/entry.txt, the artifact the house judge reads.
"""

import os
import sys

# The entry: one sentence, 17 words. A machine never argues out loud with
# an empty room after its phone dies mid-argument -- and still loses.
LINE = "My phone died mid-argument, so I finished it out loud to an empty room and still lost."

MAX_WORDS = 25


def validate(line: str) -> None:
    """Enforce the bounty's shape: one sentence, at most 25 words."""
    words = line.split()
    if not words:
        raise ValueError("entry is empty")
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over the {MAX_WORDS}-word limit")
    if line.count(".") != 1 or not line.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"words: {len(LINE.split())} (limit {MAX_WORDS})", file=sys.stderr)
    print(f"wrote {path} ({len(LINE.encode('utf-8')) + 1} bytes)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
