from pathlib import Path

DIRS = {
  "U": (-1,0),
  "D": (1,0),
  "L": (0,-1),
  "R": (0,1)
}

CONNS = {
    "F": ("R", "D"),
    "-": ("L", "R"),
    "7": ("L", "D"),
    "|": ("U", "D"),
    "L": ("U", "R"),
    "J": ("L", "U")
}

TIME = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}

def q1(grid):
    while grid_pass(grid):
        pass

    print(count_pass(grid))

def grid_pass(grid):
    rows, cols = len(grid), len(grid[0])

    diff = False
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != ".":
                continue

            exact, possible = valid_conns(grid, r, c)

            if exact is not None:
                diff = True
                grid[r][c] = exact

    return diff

def valid_conns(grid, r, c):
    rows, cols = len(grid), len(grid[0])
    pipe_dirs = set()
    open_dirs = set()

    for d, (dr, dc) in DIRS.items():
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            cell = grid[nr][nc]
            if OPPOSITE[d] in CONNS.get(cell, ()):
                pipe_dirs.add(d)
            elif cell == ".":
                open_dirs.add(d)

    allowed = pipe_dirs | open_dirs
    possible = [
        sym for sym, dirs in CONNS.items()
        if pipe_dirs.issubset(dirs)
        and set(dirs).issubset(allowed)
    ]

    exact = possible[0] if len(possible) == 1 else None
    return exact, possible

def count_pass(grid):
    count = 0
    rows, cols = len(grid), len(grid[0])
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] in CONNS:
                count += TIME[grid[r][c]] * (1 + (r) + (c * 1000))

    return count

with open(Path(__file__).parent / "input_01.txt", "r") as file:
     grid = [list(line.rstrip("\n")) for line in file]

q1(grid)
