Advent of Code osv...

Each year has its own folder (`22/`, `23/`, ...) with one folder per day (`d_01/`, ...).

## Setup

```
python3.13 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

This installs `aoclib` (the shared helpers in this repo) in editable mode, plus numpy, networkx and pytest.

## New day

```
python new_day.py 26 13         # creates 26/d_13/ from template/main.py
python 26/d_13/main.py --test   # runs on input_test.txt
python 26/d_13/main.py          # runs on input_01.txt
```

`--input NAME` picks any other file in the day's folder.

## aoclib

Grid positions are always `(row, col)`, with row growing downward.

| Module | What it has |
|---|---|
| `inputs` | `read`, `lines`, `blocks` (blank-line separated), `grid`, `ints` (signed), `uints` |
| `grids` | `DIRS4`, `DIRS8`, `UDLR`, `OPPOSITE`, `turn_right`, `turn_left`, `in_bounds`, `get`, `neighbors`, `cells`, `find`, `find_all`, `manhattan`, `show`, `to_grid` |
| `search` | `bfs`, `dijkstra`, `path`, `grid_steps`, `unit_cost` |
| `runner` | `run(q1, q2, data=...)` prints each answer with its run time |

Everything is importable from the top level: `from aoclib import grid, find, bfs, grid_steps, run`.

```python
from aoclib import bfs, find, grid, grid_steps, run

def q1(g):
    start, goal = find(g, "S"), find(g, "E")
    return bfs(start, grid_steps(g), goal=goal).get(goal)

run(q1, data=grid(__file__))
```

Tests: `pytest`
