from _2026.utils import read_input


def parse(raw: str):
    return raw.strip().splitlines()


def part1(data) -> int:
    return len(data)


def part2(data) -> int:
    return len(data)


if __name__ == "__main__":
    sample = parse(read_input(2, "sample.txt"))
    puzzle = parse(read_input(2, "input.txt"))

    print("Sample P1:", part1(sample))
    print("Puzzle P1:", part1(puzzle))
    print("Sample P2:", part2(sample))
    print("Puzzle P2:", part2(puzzle))
