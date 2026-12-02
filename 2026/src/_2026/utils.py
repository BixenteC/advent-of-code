from pathlib import Path

YEAR_ROOT = Path(__file__).resolve().parents[2]


def day_dir(day: int) -> Path:
    """Return the folder path for a given Advent of Code day."""
    return YEAR_ROOT / "days" / f"day{day:02d}"


def read_input(day: int, filename: str = "input.txt") -> str:
    """Read raw text from a day's input or sample file."""
    return (day_dir(day) / filename).read_text(encoding="utf-8")


def lines(raw: str, *, strip_each: bool = False) -> list[str]:
    """Split raw input into lines while preserving leading spaces on line 1."""
    text = raw.rstrip("\r\n")
    if not text:
        return []
    items = text.splitlines()
    return [line.strip() for line in items] if strip_each else items
