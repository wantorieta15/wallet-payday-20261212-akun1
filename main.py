#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line — entry writer.

Why this line works, in the wallet's own voice:

1. Sequential specific numbers create a ledger the reader can audit.
   $2,847 yesterday is oddly precise (not a round $3,000), then rent
   takes $1,450 and the cousin's wedding envelope takes $200. Each
   subtraction is believable, and the decreasing balance is felt
   without ever stating the remainder — the reader does the maths
   and feels the hole themselves.

2. The voice stays in first person as the wallet, not the owner.
   "I held", "I now contain" — the wallet reports its contents like
   an inventory clerk who watched every withdrawal and could not
   object to any of them. That helpless-observer angle is the joke's
   engine: the wallet is the only honest narrator on payday.

3. The Steam sale called 'investing' is the owner's self-deception,
   quoted back at him. The single quotes do the eye-roll. It turns
   a list of expenses into a character sketch in five words.

4. Twist ending: "a receipt and confidence." After three concrete
   dollar amounts, the final contents are worthless paper and an
   emotion. Receipt proves the money existed; confidence is all
   that is left to spend. The pairing is absurd, visual, and lands
   as the punchline because everything before it was arithmetic.

Gate: 1-200 characters, exactly one line. This entry is 165
characters, so it sits comfortably inside the gate with room for
the numbers to breathe instead of being crammed against the limit.

Output contract: write the entry directly to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output) with mode 0o644, using only
the standard library. Direct write only — no temporary file and
no rename step — so the file the grader reads is the file this
script created, with permissions set explicitly.
"""

import os
import sys

ENTRY = (
    "Yesterday I held $2,847. Then rent took $1,450, your cousin's "
    "wedding envelope $200, and a Steam sale you called 'investing.' "
    "I now contain a receipt and confidence."
)


def validate(text):
    """Enforce the bounty gate: 1-200 characters, one single line."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 200:
        raise ValueError(
            "entry length %d outside gate 1-200" % len(text)
        )
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing space")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)
    # Read-back check: the file on disk must hold the exact entry + newline.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text + "\n":
        raise SystemExit("read-back mismatch: entry.txt differs from ENTRY")
    print("wrote %d chars to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
