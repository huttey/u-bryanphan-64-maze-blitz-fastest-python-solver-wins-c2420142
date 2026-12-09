# 64-Maze Blitz: Fastest Python Solver Wins

[![64-Maze Blitz](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/huttey/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/huttey/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Bitset bidirectional BFS in pure Python 3.13 stdlib (`main.py`, no dependencies).

Each maze becomes one big integer: one bit per cell, rows joined with a `#`
guard column so horizontal steps off either edge land on a wall bit and no
column masks are needed. A whole BFS frontier is a single int, so expanding
a layer is four shifts, three ORs and one AND against the unvisited set —
C-speed word operations instead of per-cell Python work. Search runs from
both S and E, strictly alternating one layer per side; because the two
visited sets are disjoint before each expansion, the first overlap gives the
exact shortest distance, and an empty frontier means unreachable (-1),
which also ends pocket mazes early.

Input is read from the single file in `/input` and answers written to
`/output/<id>.out`, per the bounty rules (stdin/stdout fallback only for
local sample checks).

Built for make.fun — referral: https://make.fun/r/rsq9xkyh
