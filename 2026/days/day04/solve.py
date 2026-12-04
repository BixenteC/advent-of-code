"""--- Day 4: Perilous Pier ---"""

from _2026.utils import read_input
import math


def parse(raw: str):
    """Parses the input data."""
    return raw.strip().splitlines()


def part1(data) -> int:
    """Solves part 1 of the puzzle."""
    total_instr = 0

    for line in data:
        for length in range(1, len(line) + 1):
            instr = [None] * length
            conflict = False

            for i, letter in enumerate(line):
                if letter == "?":
                    continue
                elif instr[i % length] is None:
                    instr[i % length] = letter
                elif instr[i % length] != letter:
                    conflict = True
                    break

            if not conflict:
                total_instr += length
                break
    return total_instr


def part2(data) -> int:
    """Solves part 2 of the puzzle."""
    total_instr = 0

    data = ["".join(data)]

    for line in data:
        for length in range(1, len(line) + 1):
            instr = [None] * length
            conflict = False

            for i, letter in enumerate(line):
                if letter == "?":
                    continue
                elif instr[i % length] is None:
                    instr[i % length] = letter
                elif instr[i % length] != letter:
                    conflict = True
                    break

            if not conflict:
                total_instr += length
                break
    return total_instr


if __name__ == "__main__":
    sample = parse(read_input(4, "sample.txt"))
    puzzle = parse(read_input(4, "input.txt"))

    print("Sample P1:", part1(sample))
    print("Puzzle P1:", part1(puzzle))
    print("Sample P2:", part2(sample))
    print("Puzzle P2:", part2(puzzle))
