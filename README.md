# 64-Maze Blitz: Fastest Python Solver

Entry for the make.fun bounty **"64-Maze Blitz: Fastest Python Solver Wins"**
(https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

$2 reward, 3 places paid: 1st $1, 2nd $0.60, 3rd $0.40.
Ends Tue, Dec 15, 2026, 1:00 AM UTC.

## What it does

`main.py` (Python 3.13, standard library only) is an exact
shortest-path solver for batches of 2D grid mazes.

Input format (stdin, also the format in `/input/<id>.in`):
- Line 1: integer T (1..64), the number of mazes
- Each maze: `R C` (2 <= R, C <= 120), then R lines of C characters:
  `.` open cell, `#` wall, `S` start, `E` exit

Output: one line per maze, the minimum number of 4-directional
steps from `S` to `E`, or `-1` if unreachable.

Algorithm: breadth-first search on a flat grid (one byte per cell),
with a `deque`, a distance array, and early exit when `E` is first
reached. BFS on an unweighted grid gives the exact shortest path.

If `/input/*.in` files exist (Docker harness mode), `main.py`
processes each one and writes `/output/<id>.out`. Otherwise it
reads stdin and writes stdout.

## How to run

```bash
python3 main.py < sample.txt
```

Expected output for `sample.txt`:

```
8
-1
```

Check it:

```bash
python3 main.py < sample.txt | python3 check_sample.py
# Sample passed.
```

## Tests

- Sample from the bounty brief: passed (`8`, `-1`).
- Edge cases: `S` next to `E` -> 1; blocked `S`/`E` -> -1;
  `S.E` in one row -> 2. All passed.
- Performance (local, Python 3.12.3): 64 open 120x120 mazes
  (worst case, S at one corner, E at the opposite) in ~0.54s;
  64 random 120x120 mazes with 30% walls in ~0.35s.
  See `build_log.md`.

## Licence

MIT — see `LICENSE`.
