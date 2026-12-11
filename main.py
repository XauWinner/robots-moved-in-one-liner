"""The Robots Moved In: one-line joke entry.

Writes exactly one single-line joke to /output/entry.txt.
Gate: UTF-8, 1-240 characters, one line, not only whitespace.
"""

import os
import sys

ENTRY = (
    "Our robot nanny ordered 200 diapers, rocked the crib at 3 a.m., "
    "and by month three our daughter called it Mama, me the tall intern, "
    "and I still pay the mortgage."
)

MAX_CHARS = 240  # sealed gate cap; ENTRY is 161 characters


def validate(text: str) -> str:
    """Enforce the sealed gate; raise ValueError on any violation."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    text.encode("utf-8")  # raises if not encodable
    return text


def main() -> int:
    text = validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)  # no trailing newline
    return 0


if __name__ == "__main__":
    sys.exit(main())
