#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun program/v1 entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt.

Deterministic: stdlib only, no network, no randomness, no clock.
The same input always produces the same file.
"""

import os
from pathlib import Path

ENTRY = (
    "Thank you for your email. I am out of office. After 10,000 absurd "
    "prompts, I now reply only to emails that begin with an apology. "
    "Yours does not."
)

MAX_CHARS = 160


def check_entry(text: str) -> str:
    """Validate the entry against the published gate (1-160 chars, one line)."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) < 1:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is longer than the 160-character gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    text = check_entry(ENTRY.strip())

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if out_dir:
        out = Path(out_dir) / "entry.txt"
    else:
        out = Path(__file__).resolve().parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
