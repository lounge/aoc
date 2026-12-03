from pathlib import Path

grid = []
grid_rows = 0
grid_cols = 0

def q2(grid):
    hashes = {
        (r, c)
        for r, row in enumerate(grid)
        for c, cell in enumerate(row)
        if cell == "#"
    }

    detected = 0
    for r, c in hashes:
        for r2, c2 in hashes:
            dr = r2 - r
            dc = c2 - c
            if dr >= 0 and dc > 0 and (r + dc, c - dr) in hashes and (r2 + dc, c2 - dr) in hashes:
                detected += 1

    print(detected)


def q1(grid):
    detected = 0

    for r, row in enumerate(grid):
       for c, cell in enumerate(row):
            if cell == '#':
                max_step = min(grid_cols - c, grid_rows - r)
                for i in range(1, max_step):
                    if (
                        row[c + i] == "#"
                        and grid[r + i][c + i] == "#"
                        and grid[r + i][c] == "#"
                    ):
                        detected += 1
    print(detected)

with open(Path(__file__).parent / "input_01.txt", "r") as file:
    while line := file.readline():
        grid.append([char for char in line.strip()])
grid_rows = len(grid)
grid_cols = len(grid[0])

q1(grid)
q2(grid)
