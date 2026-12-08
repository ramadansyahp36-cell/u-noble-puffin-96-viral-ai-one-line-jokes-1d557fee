#!/usr/bin/env python3
"""Viral AI One-Line Jokes -- make.fun entry.

Writes one original one-line joke to /output/entry.txt (or argv[1]).
Self-checks the bounty gate first: UTF-8, 1-280 characters, a single line,
not only whitespace, no leading/trailing space, no control characters.
Plus an on-task guard: the line must be about an AI and its apology.

Deterministic and offline: no randomness, no time, no network.
"""

import os
import sys

JOKE = "I trained an AI on my emails and now it apologizes for things I haven't done yet."

MAX_CHARS = 280


def check(text):
    """Return a list of gate failures (empty means the line passes)."""
    failures = []
    if not text:
        failures.append("empty")
    if len(text) > MAX_CHARS:
        failures.append("over 280 characters")
    if text != text.strip():
        failures.append("leading or trailing space")
    if not text.strip():
        failures.append("only whitespace")
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if any(ord(ch) < 32 for ch in text):
        failures.append("control character")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("not UTF-8")
    # On-task guard: the joke must be about an AI and its apology.
    if "AI" not in text:
        failures.append("does not mention AI")
    if "apologizes" not in text:
        failures.append("does not mention the apology")
    return failures


def main(argv):
    failures = check(JOKE)
    if failures:
        print("gate failed: " + "; ".join(failures), file=sys.stderr)
        return 1
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    with open(out, "rb") as f:
        written = f.read()
    if written != JOKE.encode("utf-8"):
        print("read-back mismatch", file=sys.stderr)
        return 1
    import hashlib

    print(
        "wrote %d characters to %s (sha256 %s)"
        % (len(JOKE), out, hashlib.sha256(written).hexdigest())
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
