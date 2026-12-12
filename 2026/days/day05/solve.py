"""--- Day 5: Rhythmic Factory ---"""

from collections.abc import Callable, Iterable
from collections import deque
from _2026.utils import read_input


def parse_button(btn: str) -> Callable[[int], int]:
    """Parses a button string into a callable function."""
    op = btn.strip("[]")

    if op == "bksp":
        return lambda x: x // 10
    if op == "oct":
        return lambda x: int(oct(x)[2:])
    if "->" in op:
        src, dst = op.split("->", 1)
        return lambda x, a=src, b=dst: int(str(x).replace(a, b))
    if op.startswith("*"):
        factor = int(op[1:])
        return lambda x, f=factor: x * f
    if op.startswith("/"):
        divisor = int(op[1:])
        return lambda x, d=divisor: x // d

    return lambda x, digits=op: int(digits) if x == 0 else int(f"{x}{digits}")


def bfs_visited(
    start: int,
    neighbors_fn: Callable[[int], Iterable[int]],
    max_depth: int,
) -> set[int]:
    """BFS"""
    visited = {start}
    queue = deque([(start, 0)])

    while queue:
        state, depth = queue.popleft()
        if depth == max_depth:
            continue
        for nxt in neighbors_fn(state):
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, depth + 1))

    return visited


def parse(raw: str):
    """Parses the input data."""
    return raw.strip().splitlines()


def part1(data) -> int:
    """Solves part 1 of the puzzle."""
    buttons = data[0].split()
    actions = [parse_button(b) for b in buttons]
    seen = bfs_visited(0, lambda val: [act(val) for act in actions], max_depth=3)
    answer = sum(seen)
    return answer


def part2(data) -> int:
    """Solves part 2 of the puzzle."""
    max_value = 9999
    buttons = data[0].split()
    actions = [parse_button(b) for b in buttons]
    visited = {0}
    queue = deque([0])

    while queue:
        val = queue.popleft()

        for act in actions:
            nxt = act(val)
            # If exceeding 4 digits (or negative), the button does nothing -> stay at `val`
            if nxt > max_value or nxt < 0:
                nxt = val

            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)

    return sum(visited)


if __name__ == "__main__":
    sample = parse(read_input(5, "sample.txt"))
    puzzle = parse(read_input(5, "input.txt"))

    print("Sample P1:", part1(sample))
    print("Puzzle P1:", part1(puzzle))
    print("Sample P2:", part2(sample))
    print("Puzzle P2:", part2(puzzle))
