"""The microwave's best excuse, served up as a make.fun entry.

Every kitchen has a microwave, and every microwave has, at some
point, been blamed for something it did not do. This bounty asks
for the microwave's best excuse, and the entry lives in entry.txt
beside this file.

This script does three small jobs and nothing else:

1. Read the excuse from entry.txt.
2. Check it is a real entry: at least 1 character and at most 280,
   the bounty's length limit.
3. Write it unchanged to the output directory named by the
   MAKEFUN_OUTPUT_DIR environment variable, which is where the
   make.fun harness looks for it.

It needs nothing beyond the Python standard library. There is no
network use, no third-party package, and the excuse text is never
altered -- a bad length fails the run instead of being silently
fixed.
"""

import os
import sys
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 280


def load_excuse() -> str:
    """Fetch the excuse text from entry.txt in this folder."""
    here = Path(__file__).resolve().parent
    return (here / "entry.txt").read_text(encoding="utf-8")


def check_length(excuse: str) -> None:
    """Stop the run if the excuse is empty or over the limit."""
    size = len(excuse)
    if size < MIN_CHARS:
        print("error: the excuse is empty", file=sys.stderr)
        raise SystemExit(1)
    if size > MAX_CHARS:
        # Report the real size, not just "too long", so trimming is
        # a one-step job instead of guesswork.
        print(
            f"error: the excuse is {size} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        raise SystemExit(1)


def hand_over(excuse: str) -> Path:
    """Place the excuse in the harness output directory."""
    out = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out.mkdir(parents=True, exist_ok=True)
    final = out / "entry.txt"
    final.write_text(excuse, encoding="utf-8")
    return final


def main() -> int:
    excuse = load_excuse()
    check_length(excuse)
    final = hand_over(excuse)
    # Print the destination so the harness run leaves a trace.
    print(f"microwave excuse written to {final}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
