"""Sharpest line about work in 2027.

The joke lands because it is self-aware: the person whose job the
machine took is now the machine's unpaid supervisor, and the punchline
is the promotion nobody asked for. One sentence, no setup, no moral.
"""

import os
from pathlib import Path

ENTRY = (
    "In 2027 my job is supervising the AI that replaced me, "
    "which mostly means apologizing for it in meetings."
)

MAX_CHARS = 140


def check_line(text):
    """Keep the entry a single sharp line inside the limit."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if "\n" in stripped:
        raise ValueError("entry must be one line")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, limit {MAX_CHARS}")
    if stripped[-1] not in ".!?":
        raise ValueError("one-liner must end with terminal punctuation")
    return stripped


def main():
    line = check_line(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
