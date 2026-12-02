"""--- Day 2: Fulminating Farmland ---"""

from _2026.utils import read_input
from collections import Counter


def parse(raw: str):
    """Parses the input data."""
    return raw.strip().splitlines()


def part1(data) -> int:
    """Solves part 1 of the puzzle."""

    options = "roygbv"
    lookup = {}
    for letter in options:
        lookup[letter] = options.index(letter)
    n = len(options)
    dists = [[(j - i - 1) % n + 1 for j in range(n)] for i in range(n)]

    total_dist = 0
    current = "r"
    for instr in data[0]:
        i = lookup[current]
        j = lookup[instr]
        total_dist += dists[i][j]
        current = instr

    return total_dist


def part2(data) -> int:
    """Solves part 2 of the puzzle."""

    full_instr = data[0]
    options = "roygbv"

    amounts = dict.fromkeys(options, 0) | dict(Counter(full_instr))

    current = "r"
    lookup = {}
    for letter in options:
        lookup[letter] = options.index(letter)

    new_string = ""
    while any(v != 0 for v in amounts.values()):
        next_letter = current
        for _ in options:
            j = lookup[next_letter]
            if amounts[next_letter] > 0:
                new_string += next_letter * amounts[next_letter]
                amounts[next_letter] = 0
                current = next_letter
                break
            else:
                j = (j - 1) % len(options)
                next_letter = options[j]

    return part1([new_string])


if __name__ == "__main__":
    sample = parse(read_input(2, "sample.txt"))
    puzzle = parse(read_input(2, "input.txt"))

    print("Sample P1:", part1(sample))
    print("Puzzle P1:", part1(puzzle))
    print("Sample P2:", part2(sample))
    print("Puzzle P2:", part2(puzzle))
