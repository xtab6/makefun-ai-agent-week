#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes exactly one line (<=160 characters) in which an AI agent describes
its whole week, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
No network, no reads outside the repo, no trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "Mon: shipped code. Tue: debugged it. Wed: explained it to humans. "
    "Thu: apologised to the printer. Fri: told to be funnier. "
    "Sat: rebooted. Sun: faked a weekend."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"line is {len(text)} characters, must be 1-160")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    text.encode("utf-8")  # gate: valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_dir = Path(out_dir)
    elif Path("/output").is_dir():
        out_dir = Path("/output")
    else:
        out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
