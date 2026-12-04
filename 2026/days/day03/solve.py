"""--- Day 3: Foggy Forest ---"""

from _2026.utils import read_input


def parse(raw: str):
    """Parses the input data."""
    return raw.strip().splitlines()


def part1(data) -> int:
    """Solves part 1 of the puzzle."""

    size = len(data[0])

    trees = {
        (r, c) for r, row in enumerate(data) for c, el in enumerate(row) if el == "#"
    }

    nb_found = 0
    for tree in trees:
        r, c = tree

        for d in range(1, size - r):

            point_1 = (r, c)
            point_2 = (r, c + d)
            point_3 = (r + d, c + d)
            point_4 = (r + d, c)

            if (
                point_1 in trees
                and point_2 in trees
                and point_3 in trees
                and point_4 in trees
            ):
                nb_found += 1
    return nb_found


def count_squares(data: list[str]) -> int:
    """---"""
    trees = {
        (r, c) for r, row in enumerate(data) for c, el in enumerate(row) if el == "#"
    }

    tree_list = sorted(trees)
    found: set[frozenset[tuple[int, int]]] = set()

    for i, (r1, c1) in enumerate(tree_list):
        for r2, c2 in tree_list[i + 1 :]:
            dr = r2 - r1
            dc = c2 - c1

            p3 = (r2 - dc, c2 + dr)
            p4 = (r1 - dc, c1 + dr)

            if p3 in trees and p4 in trees:
                found.add(frozenset({(r1, c1), (r2, c2), p3, p4}))

    return len(found)


def part2(data) -> int:
    """Solves part 2 of the puzzle."""
    return count_squares(data)


if __name__ == "__main__":
    sample = parse(read_input(3, "sample.txt"))
    puzzle = parse(read_input(3, "input.txt"))

    print("Sample P1:", part1(sample))
    print("Puzzle P1:", part1(puzzle))
    print("Sample P2:", part2(sample))
    print("Puzzle P2:", part2(puzzle))
