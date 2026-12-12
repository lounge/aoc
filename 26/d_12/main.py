import re
from itertools import chain
from pathlib import Path

import numpy as np


def expand_grid(rooms, grid, mode):
    pattern_grid = grid if grid is not None else rooms["T"][0]

    lookup = {k: v[mode] for k, v in rooms.items()}

    mega_grid = []
    for row in pattern_grid:
        sub_grids = [lookup[cell] for cell in row]

        for r in zip(*sub_grids):
            mega_grid.append(list(chain.from_iterable(r)))

    return mega_grid

def expand_grid_np(rooms, grid, mode):
    rooms_np = {k: [np.array(grid) for grid in v] for k, v in rooms.items()}
    pattern_grid = grid if grid is not None else rooms_np["T"][0]
    lookup = {k: v[mode] for k, v in rooms_np.items()}

    blocks = [[lookup[cell] for cell in row] for row in pattern_grid]
    return np.block(blocks)


with open(Path(__file__).parent / "input_test.txt", "r") as file:
    rooms = {}

    pattern = r'"([a-zA-Z0-9])"'

    room = ""
    grid = []
    for line in file:
        match = re.search(r'"([a-zA-Z0-9]+)"', line)
        if match is not None:
            room = match.group(1)
            continue
        if line == "\n":
            if room in rooms and len(rooms[room]) == 5:
                rooms[room] = (rooms[room], grid)
            elif len(grid) > 0:
                rooms[room] = grid
            grid = []
        else:
            grid.append([c for c in line.rstrip()])

    mega_grid = None

    for i in range(8):
        mega_grid = expand_grid_np(rooms, mega_grid, 0)
        print(i)

    mega_grid = expand_grid_np(rooms, mega_grid, 1)
    print("END")
