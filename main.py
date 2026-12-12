#!/usr/bin/env python3
"""Last words of a dying laptop, battery at one percent.

No setup, no backstory: eighty-four tabs held to the end,
one final instruction about the browser history, and a
burial request. Standard library only, no network.
Revised after gate check: ASCII and length window asserted.
"""

import os
from pathlib import Path

LAST_WORDS = (
    "Tell Chrome I held all 84 tabs as long as I could. "
    "Clear my history. Bury me with my charger."
)
MIN_CHARS, MAX_CHARS = 1, 120


def gate(text):
    """The contest wants 1-120 characters on a single line."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"{len(text)} chars outside {MIN_CHARS}-{MAX_CHARS}")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("last words must be one trimmed line")
    if not text.isascii():
        raise ValueError("English only, plain ASCII keeps it honest")
    return text


def main():
    words = gate(LAST_WORDS)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(words + "\n", encoding="utf-8")
    print(f"final transmission: {len(words)} chars -> {target}")


if __name__ == "__main__":
    main()
