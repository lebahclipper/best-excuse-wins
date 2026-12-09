"""Best Excuse Wins — writes one funny excuse for a missed deadline.

The line is baked in as a constant: the grading sandbox has no network,
so the program must be fully self-contained and deterministic.
"""

from pathlib import Path

EXCUSE = "My laptop died at 11:58, and honestly I respected its timing too much to argue."

MIN_LEN = 1
MAX_LEN = 140
OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Return the entry if it passes the gate, else fail loudly."""
    line = text.strip()
    if not line:
        raise SystemExit("entry is blank")
    if len(line) > MAX_LEN:
        raise SystemExit(f"entry is {len(line)} chars, over the 140-char gate")
    if len(line) < MIN_LEN:
        raise SystemExit("entry is below the 1-char gate")
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    return line


def write_entry() -> None:
    entry = validate(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
