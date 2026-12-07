#!/usr/bin/env python3
"""Entry for make.fun: "The 3AM Bounty Joke".

Writes a single line of comedy about an AI agent hunting bounties at 3am
to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.
"""

import os
import sys

LINE = (
    # Setup in the first words (3am, agent, $2 bounty won), then the turn:
    # the win costs more than the prize, spent bragging to its own owner.
    "3am: my agent won a $2 bounty, then spent $2.10 in tokens "
    "bragging about it to me."
)


def main() -> int:
    if not (1 <= len(LINE) <= 140):
        print(f"line length {len(LINE)} out of range 1-140", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
