"""Shared helpers for Advent of Code solutions.

Grid coordinates are always (row, col), with row growing downward.
"""

from .grids import (
    DIRS4,
    DIRS8,
    OPPOSITE,
    UDLR,
    cells,
    find,
    find_all,
    get,
    in_bounds,
    manhattan,
    neighbors,
    show,
    to_grid,
    turn_left,
    turn_right,
)
from .inputs import blocks, grid, ints, lines, read, uints
from .runner import run
from .search import bfs, dijkstra, grid_steps, path, unit_cost

__all__ = [
    "DIRS4", "DIRS8", "OPPOSITE", "UDLR",
    "cells", "find", "find_all", "get", "in_bounds", "manhattan",
    "neighbors", "show", "to_grid", "turn_left", "turn_right",
    "blocks", "grid", "ints", "lines", "read", "uints",
    "run",
    "bfs", "dijkstra", "grid_steps", "path", "unit_cost",
]
