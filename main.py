"""64-Maze Blitz solver.

Bitset bidirectional BFS: each frontier is one Python big int, so a whole
BFS layer expands with a few C-speed shifts/ands instead of per-cell work.
Cell i (row-major, 0 = top-left) is bit (N-1-i), matching the order of the
binary string the grid is parsed from.
"""

import os
import sys

# '#' -> '0', everything else ('.', 'S', 'E') -> '1'
_TABLE = b"1" * 35 + b"0" + b"1" * (256 - 36)


def solve_one(rows, r, c):
    """Minimum 4-directional steps from S to E, or -1 if unreachable."""
    # Join rows with a '#' guard column (width c+1): a horizontal step off
    # either edge lands on a guard wall, so no column masks are needed and
    # intersecting with the unvisited set rejects walls, guards and repeats
    # in one operation.
    grid = b"#".join(rows)
    width = c + 1
    n = len(grid)
    open_mask = int(grid.translate(_TABLE), 2)
    start = 1 << (n - 1 - grid.find(b"S"))
    target = 1 << (n - 1 - grid.find(b"E"))

    frontier_a, visited_a = start, start
    unvisited_a = open_mask ^ start
    frontier_b, visited_b = target, target
    unvisited_b = open_mask ^ target
    depth = 0  # layers expanded so far, both sides combined

    # Strictly alternate one layer per side. Before each expansion the two
    # visited sets are disjoint, so the first overlap is at exact distance
    # depth + 1.
    while frontier_a and frontier_b:
        f = frontier_a
        frontier_a = (
            (f >> 1) | (f << 1) | (f >> width) | (f << width)
        ) & unvisited_a
        if frontier_a & visited_b:
            return depth + 1
        visited_a |= frontier_a
        unvisited_a ^= frontier_a
        depth += 1
        if not frontier_a:
            break

        f = frontier_b
        frontier_b = (
            (f >> 1) | (f << 1) | (f >> width) | (f << width)
        ) & unvisited_b
        if frontier_b & visited_a:
            return depth + 1
        visited_b |= frontier_b
        unvisited_b ^= frontier_b
        depth += 1

    return -1


def solve(data):
    tokens = data.split()
    if not tokens:
        return b""
    t = int(tokens[0])
    pos = 1
    answers = []
    for _ in range(t):
        r = int(tokens[pos])
        c = int(tokens[pos + 1])
        pos += 2
        rows = tokens[pos:pos + r]
        pos += r
        answers.append(str(solve_one(rows, r, c)))
    return ("\n".join(answers) + "\n").encode()


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        stem = name[:-3] if name.endswith(".in") else name
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + stem + ".out", "wb") as fh:
            fh.write(solve(data))
    else:
        # Local sample check only; grading always provides /input.
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
