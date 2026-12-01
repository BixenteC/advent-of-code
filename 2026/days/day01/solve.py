"""--- Day 1: Dusty Shed ---"""

from pathlib import Path
import math

HERE = Path(__file__).parent


def parse(raw: str):
    """Parses the input data."""
    return raw.strip().splitlines()


def part1(data) -> int:
    """Solves part 1 of the puzzle."""

    id_occurrances = {}

    for number in data:
        if int(number) in id_occurrances:
            id_occurrances[int(number)] += 1
        else:
            id_occurrances[int(number)] = 1

    top_three = dict(
        sorted(id_occurrances.items(), key=lambda item: item[1], reverse=True)[:3]
    )

    mul = math.prod(top_three.keys())

    return mul


def part2(data) -> int:
    """Solves part 2 of the puzzle."""

    id_occurrances = {}

    for number in data:
        if int(number) in id_occurrances:
            id_occurrances[int(number)] += 1
        else:
            id_occurrances[int(number)] = 1

    lowest_three = dict(
        sorted(id_occurrances.items(), key=lambda item: item[1], reverse=False)[:3]
    )

    mul = math.prod(lowest_three.keys())

    return mul


if __name__ == "__main__":
    sample = parse((HERE / "sample.txt").read_text())
    puzzle = parse((HERE / "input.txt").read_text())

    print("Sample P1:", part1(sample))
    print("Sample P2:", part2(sample))
    print("Puzzle P1:", part1(puzzle))
    print("Puzzle P2:", part2(puzzle))
