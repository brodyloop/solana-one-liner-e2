#!/usr/bin/env python3
"""The Solana One-Liner Open - entry 2.

Writes a single line of copy pitching Solana to /output/entry.txt.
The gate accepts UTF-8 text of 1-200 characters, one line, not blank.
"""

from pathlib import Path

ENTRY_LINE = (
    "Solana processes thousands of payments at once, so a whole stadium "
    "can buy a hot dog at halftime without the line freezing."
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200


def problem_with(line: str) -> str | None:
    """Return why a line fails the gate, or None when it passes."""
    if not line.strip():
        return "entry is blank"
    if "\n" in line or "\r" in line:
        return "entry spans more than one line"
    if len(line) > MAX_CHARS:
        return f"entry is {len(line)} chars, over the {MAX_CHARS} cap"
    return None


def main() -> None:
    problem = problem_with(ENTRY_LINE)
    if problem is not None:
        raise SystemExit(f"invalid entry: {problem}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY_LINE, encoding="utf-8")
    saved = OUTPUT.read_text(encoding="utf-8")
    if saved != ENTRY_LINE or saved.splitlines() != [ENTRY_LINE]:
        raise SystemExit("written entry differs from the validated line")
    print(f"wrote entry ({len(ENTRY_LINE)} chars) to {OUTPUT}")
    print(f"entry: {ENTRY_LINE}")


if __name__ == "__main__":
    main()
