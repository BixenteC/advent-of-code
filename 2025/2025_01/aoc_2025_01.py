# aoc_2025_01.py

import pathlib
import sys


def parse(puzzle_input):
    """Parse input."""
    return [(str(line[0]), int(line[1:])) for line in puzzle_input.split("\n")]


def part1(data):
    """Solve part 1."""
    position = 50
    count = 0
    for rotation in data:
        direction, amount = rotation
        if direction == "L":
            amount = 100 - amount
        position = (position + amount) % 100
        if position == 0:
            count += 1
    return count


def part2(data):
    """Solve part 2."""
    position = 50
    count = 0
    for rotation in data:
        print("---")
        print(rotation)
        direction, amount = rotation
        if direction == "L":
            amount *= -1
        new_position = (position + amount) % 100

        if (position + amount >= 100 or position + amount <= 0) and position != 0:
            times_zero = (abs(amount) - (abs(amount) % 100)) / 100 + 1
            print("timeszero", times_zero)
            if abs(amount) > 100:
                count += int(times_zero)
            elif new_position == 0:
                count += 0
            else:
                count += 1
        if new_position == 0:
            count += 1
        print(position, new_position)
        position = new_position
        print(count)
    return count


def solve(puzzle_input):
    """Solve the puzzle for the given input."""
    data = parse(puzzle_input)
    solution1 = part1(data)
    solution2 = part2(data)

    return solution1, solution2


if __name__ == "__main__":
    for path in sys.argv[1:]:
        puzzle_input = pathlib.Path(path).read_text().strip()
        solutions = solve(puzzle_input)
        print("\n".join(str(solution) for solution in solutions))
