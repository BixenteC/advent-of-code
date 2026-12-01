# aoc_2025_02.py

import pathlib
import sys
from functools import reduce
import copy


def parse(puzzle_input):
    """Parse input."""
    return [tuple(map(int, line.split("-"))) for line in puzzle_input.split(",")]


def part1(data):
    """Solve part 1."""
    total_sum = 0
    for full_range in data:
        start, end = full_range

        sublengths = list(
            filter(
                lambda x: x % 2 == 0,
                list(range(len(str(start)), len(str(end)) + 1)),
            )
        )
        for sublength in sublengths:
            new_start = (
                start if len(str(start)) % 2 == 0 else int("1" + (sublength - 1) * "0")
            )
            new_end = end if len(str(end)) % 2 == 0 else int("9" * sublength)
            new_start = int(str(new_start)[: int(sublength / 2)])
            new_end = int(str(new_end)[: int(sublength / 2)])

            for number in range(new_start, new_end + 1):
                solution = int(str(number) * 2)
                if start <= solution and solution <= end:
                    total_sum += solution
    return total_sum


def factors(n):
    return [[i, n // i] for i in range(1, int(n**0.5) + 1) if n % i == 0]


def factors_combinations(factors_list):
    factors_copy = copy.deepcopy(factors_list)
    for factor in factors_list:
        if not 1 in factor and factor[0] != factor[1]:
            factors_copy.append([factor[1], factor[0]])
    return factors_copy


def part2(data):
    """Solve part 2."""
    total_sum = 0
    for full_range in data:
        start, end = full_range

        sublengths = list(range(len(str(start)), len(str(end)) + 1))

        for sublength in sublengths:
            factors_list = factors_combinations(factors(sublength))
            for factor_combination in factors_list:
                factor_1, factor_2 = factor_combination
                number_to_check_1 = str(start)[:factor_1] * factor_2

    return total_sum


def solve(puzzle_input):
    """Solve the puzzle for the given input."""
    data = parse(puzzle_input)
    solution1 = part1(data)
    solution2 = part2(data)

    return solution1, solution2


if __name__ == "__main__":
    for path in sys.argv[1:]:
        print(f"{path}:")
        puzzle_input = pathlib.Path(path).read_text().strip()
        solutions = solve(puzzle_input)
        print("\n".join(str(solution) for solution in solutions))
