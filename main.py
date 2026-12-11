"""Standup Status: The AI Agent One-Liner.

Writes one status update (<=160 chars) to /output/entry.txt:
what shipped, what is next, and what is blocking — with the
second beat the logs would rather forget.
"""

import os

MAX_CHARS = 160  # sealed gate: /output/entry.txt must be 1..160 characters

LINE = (
    "Shipped the migration at 04:05, rolled back at 04:06, shipped again "
    "at 04:07. Today: explaining the middle one. Blocked: Priya "
    "screenshotted it; logs deny it."
)


def validate(line: str) -> str:
    """Fail loudly rather than ship an invalid entry: one non-blank
    line inside the 160-character gate, standup beats intact."""
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert "\n" not in line and line.strip(), "must be one non-blank line"
    for beat in ("Shipped", "Today:", "Blocked:"):
        assert beat in line, f"missing standup beat: {beat}"
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(validate(LINE) + "\n")


if __name__ == "__main__":
    main()
