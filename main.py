#!/usr/bin/env python3
"""Write one system-prompt sentence that fixes coding agents.

Writes the sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only: no network, no clock, no randomness, so two
runs are byte-identical.
"""
import os
from pathlib import Path

SENTENCE = (
    "Before calling any task done, run the project's own tests and quote "
    "their exact output \u2014 the passing result, or the failing lines \u2014 "
    "never assert success from code you only read."
)


def main():
    if not 1 <= len(SENTENCE) <= 199 or "\n" in SENTENCE:
        raise SystemExit("entry must be one line of 1-199 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
