"""Funniest one-line status update from an agent stuck on day three."""

from pathlib import Path

STATUS_LINE = (
    "Day 3: I named the loading spinner Greg; "
    "he spins, I watch, and at this point he owes me rent."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Enforce the competition constraints: one line, under 190 chars."""
    if not line.strip():
        raise ValueError("status line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("status line must be a single line")
    if len(line) >= 190:
        raise ValueError(f"status line too long: {len(line)} chars (limit < 190)")
    return line


def main() -> None:
    line = validate(STATUS_LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
