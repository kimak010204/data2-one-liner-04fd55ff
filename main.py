#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line -- the funniest explanation an AI agent could offer for
renaming every variable in a codebase to data2 -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).

Deterministic, offline, no network, no secrets.
"""

import os
import sys

LINE = (
    "I renamed every variable to data2 so autocomplete only has one "
    "suggestion. It suggests data2. It has never been wrong."
)


def validate_gate(path: str) -> str:
    """Read back the written file and enforce the competition gate:
    UTF-8 text, exactly one line, 1-200 characters, not only whitespace."""
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # raises UnicodeDecodeError if not UTF-8
    lines = text.splitlines()
    assert len(lines) == 1, f"gate: expected 1 line, got {len(lines)}"
    line = lines[0]
    assert 1 <= len(line) <= 200, f"gate: length {len(line)} out of 1-200"
    assert line.strip(), "gate: line is only whitespace"
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    checked = validate_gate(path)
    assert checked == LINE, "gate: read-back mismatch"
    print(checked)


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, UnicodeDecodeError, OSError) as exc:
        print(f"error: entry failed the gate: {exc}", file=sys.stderr)
        sys.exit(1)
