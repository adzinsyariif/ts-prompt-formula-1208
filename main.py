#!/usr/bin/env python3
"""Write the reusable one-shot TypeScript prompt formula to /output/entry.txt.

The formula lives in formula.txt next to this script; the path is resolved
relative to the script location, never the working directory.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FORMULA_PATH = HERE / "formula.txt"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> int:
    try:
        raw = FORMULA_PATH.read_bytes()
    except OSError as exc:
        print(f"cannot read {FORMULA_PATH}: {exc}", file=sys.stderr)
        return 1
    try:
        formula = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"formula.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    text = formula.strip() + "\n"
    if not formula.strip():
        print("formula.txt is empty after stripping whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 1000:
        print(f"formula is {len(text)} chars, must be 1-1000", file=sys.stderr)
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
