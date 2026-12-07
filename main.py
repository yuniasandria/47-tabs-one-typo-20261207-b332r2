"""47 Tabs, One Typo — v2 (batch 332r2, fresh rebuild).

Writes the winning one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure stdlib only: os + pathlib.
"""
import os
from pathlib import Path

# Live gate (detail endpoint, 2026-12-07): /output/entry.txt must be
# UTF-8 text of 1 to 200 characters. The line is 126 chars + newline.
MAX_CHARS = 200

LINE = (
    "The typo was one missing comma, and 47 tabs later the comma "
    "has a fan club and I have a restraining order from my own browser."
)

if not 1 <= len(LINE) <= MAX_CHARS - 1:
    raise SystemExit("LINE violates the 1-200 character gate")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("ENTRY_OUT")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
