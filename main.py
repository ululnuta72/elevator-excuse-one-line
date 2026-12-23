"""One-line elevator excuse for a make.fun program/v1 bounty.

The grader runs this file and reads /output/entry.txt. Locally,
MAKEFUN_OUTPUT_DIR can point at a scratch folder instead.
"""

import os
from pathlib import Path

# The elevator speaks for itself: one petty, specific grudge, with the
# punchline held to the very end of the line.
LINE = (
    "I stopped between 9 and 10 because the corgi from 10 rides me one "
    "floor, farts exactly on my ding, and its owner glares at me like I did it."
)


def validate(line: str) -> str:
    """Return the trimmed line, or raise if it breaks the brief."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if len(cleaned) > 160:
        raise ValueError(f"entry is {len(cleaned)} characters, over the 160 cap")
    if not cleaned.isascii():
        raise ValueError("entry must be plain ASCII English")
    if cleaned != line:
        raise ValueError("entry must already be trimmed")
    return cleaned


def main() -> None:
    text = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
