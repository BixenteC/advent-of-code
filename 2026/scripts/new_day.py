"""-"""

import sys
from pathlib import Path

YEAR_ROOT = Path(__file__).resolve().parents[1]

SOLVE_TEMPLATE = """from _2026.utils import read_input


def parse(raw: str):
    \"\"\"Parses the input data.\"\"\"
    return raw.strip().splitlines()


def part1(data) -> int:
    \"\"\"Solves part 1 of the puzzle.\"\"\"
    return len(data)


def part2(data) -> int:
    \"\"\"Solves part 2 of the puzzle.\"\"\"
    return len(data)


if __name__ == "__main__":
    sample = parse(read_input({day}, "sample.txt"))
    puzzle = parse(read_input({day}, "input.txt"))

    print("Sample P1:", part1(sample))
    print("Puzzle P1:", part1(puzzle))
    print("Sample P2:", part2(sample))
    print("Puzzle P2:", part2(puzzle))
"""


def create_day(day: int, year_root: Path = YEAR_ROOT) -> Path:
    if day < 1 or day > 31:
        raise ValueError(f"Day must be between 1 and 31, got {day}")

    day_dir = year_root / "days" / f"day{day:02d}"
    day_dir.mkdir(parents=True, exist_ok=True)

    solve_path = day_dir / "solve.py"
    if not solve_path.exists():
        solve_path.write_text(SOLVE_TEMPLATE.format(day=day), encoding="utf-8")

    for filename in ("sample.txt", "input.txt"):
        file_path = day_dir / filename
        if not file_path.exists():
            file_path.touch()

    return day_dir


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: uv run python new_day.py <day_number>")

    try:
        day = int(sys.argv[1])
    except ValueError as exc:
        raise SystemExit(f"Invalid day number: {sys.argv[1]!r}") from exc

    try:
        day_dir = create_day(day)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc

    print(f"Created/verified: {day_dir.relative_to(YEAR_ROOT)}")


if __name__ == "__main__":
    main()
