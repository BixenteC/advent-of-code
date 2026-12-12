"""--- Day 6: Obscured Airfield ---"""

from collections import defaultdict
from collections import deque

from _2026.utils import read_input


def parse_adj(data) -> dict[int, set[int]]:
    """Parses the input data into an adjacency list representation of the graph."""
    adj: dict[int, set[int]] = defaultdict(set)
    lines = data.splitlines() if isinstance(data, str) else data
    for line in lines:
        line = line.strip()
        if not line or "-" not in line:
            continue
        left, right = line.split("-", 1)
        u = int(left.strip())
        for v_str in right.split(","):
            v_str = v_str.strip()
            if v_str:
                v = int(v_str)
                if u != v:
                    adj[u].add(v)
                    adj[v].add(u)
    return adj


def build_grid(adj: dict[int, set[int]]) -> dict[int, tuple[int, int]]:
    """Builds a grid mapping from node IDs to (row, col) coordinates."""
    corners = [u for u, nbrs in adj.items() if len(nbrs) == 2]
    if len(corners) != 4:
        raise ValueError(f"Expected 4 corners, got {len(corners)}")

    c0 = corners[0]
    n1, n2 = sorted(adj[c0])

    pos: dict[int, tuple[int, int]] = {c0: (0, 0), n1: (0, 1), n2: (1, 0)}
    grid: dict[tuple[int, int], int] = {(0, 0): c0, (0, 1): n1, (1, 0): n2}

    # Walk top edge: (0, 1) -> (0, 2) -> ... -> (0, width - 1)
    col = 1
    while len(adj[grid[(0, col)]]) > 2:
        prev = grid[(0, col)]
        nxt = next(nbr for nbr in adj[prev] if nbr not in pos and len(adj[nbr]) <= 3)
        col += 1
        pos[nxt] = (0, col)
        grid[(0, col)] = nxt
    width = col + 1

    # Walk left edge: (1, 0) -> (2, 0) -> ... -> (height - 1, 0)
    row = 1
    while len(adj[grid[(row, 0)]]) > 2:
        prev = grid[(row, 0)]
        nxt = next(nbr for nbr in adj[prev] if nbr not in pos and len(adj[nbr]) <= 3)
        row += 1
        pos[nxt] = (row, 0)
        grid[(row, 0)] = nxt
    height = row + 1

    # Fill interior row by row, column by column
    for r in range(1, height):
        for c in range(1, width):
            top = grid[(r - 1, c)]
            left = grid[(r, c - 1)]
            diag = grid[(r - 1, c - 1)]
            candidates = (adj[top] & adj[left]) - {diag}
            if len(candidates) != 1:
                raise ValueError(
                    f"Expected 1 candidate at ({r}, {c}), got {candidates}"
                )
            node = next(iter(candidates))
            pos[node] = (r, c)
            grid[(r, c)] = node

    return pos


def solve_coordinate(
    pos: dict[int, tuple[int, int]],
    anchors: dict[int, tuple[int, int]],
    target_id: int,
) -> tuple[int, int]:
    """Solves for the (x, y) coordinate of the target node using the anchor points."""
    (id1, (x1, y1)), (id2, (x2, y2)), (id3, (x3, y3)) = list(anchors.items())
    r1, c1 = pos[id1]
    r2, c2 = pos[id2]
    r3, c3 = pos[id3]

    dr2, dc2 = r2 - r1, c2 - c1
    dr3, dc3 = r3 - r1, c3 - c1

    dx2, dy2 = x2 - x1, y2 - y1
    dx3, dy3 = x3 - x1, y3 - y1

    det = dr2 * dc3 - dc2 * dr3
    if det == 0:
        raise ValueError("Anchor points are collinear on the grid.")

    dx_r = (dx2 * dc3 - dc2 * dx3) / det
    dx_c = (dr2 * dx3 - dx2 * dr3) / det

    dy_r = (dy2 * dc3 - dc2 * dy3) / det
    dy_c = (dr2 * dy3 - dy2 * dr3) / det

    rt, ct = pos[target_id]
    drt, dct = rt - r1, ct - c1

    xt = round(x1 + drt * dx_r + dct * dx_c)
    yt = round(y1 + drt * dy_r + dct * dy_c)
    return xt, yt


def parse(raw: str):
    """Parses the input data."""
    return raw.strip().splitlines()


def bfs_distances(start: int, adj: dict[int, set[int]]) -> dict[int, int]:
    """Computes the distances from the start node to all other nodes using BFS."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        for nxt in adj[cur]:
            if nxt not in dist:
                dist[nxt] = dist[cur] + 1
                queue.append(nxt)
    return dist


def part1(data) -> int:
    """Solves part 1 of the puzzle."""

    adj: dict[int, set[int]] = defaultdict(set)

    for line in data:
        line = line.strip()
        if not line:
            continue
        left, right = line.split("-", 1)
        u = int(left)
        for v_str in right.split(","):
            v = int(v_str)
            if u != v:
                adj[u].add(v)
                adj[v].add(u)

    corners = [node for node, neighbors in adj.items() if len(neighbors) == 2]
    corner_dists = [bfs_distances(c, adj) for c in corners]
    center = min(
        adj.keys(),
        key=lambda node: max(d[node] for d in corner_dists),
    )

    return center


def part2(data, target_id: int) -> int:
    """Solves part 2 of the puzzle."""
    adj = parse_adj(data)
    pos = build_grid(adj)
    anchors = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }
    x, y = solve_coordinate(pos, anchors, target_id)
    return f"{x},{y}"


if __name__ == "__main__":
    sample = parse(read_input(6, "sample.txt"))
    puzzle = parse(read_input(6, "input.txt"))

    print("Sample P1:", part1(sample))
    print("Puzzle P1:", part1(puzzle))
    print("Sample P2:", part2(sample, 7))
    print("Puzzle P2:", part2(puzzle, 2026))
