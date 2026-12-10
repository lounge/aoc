import heapq
import math
import re
from pathlib import Path


def q1(grids):
    instr = []
    for grid in grids:
        grid_sum = 0
        start_goal = find_start_goal(grid)
        for sg in start_goal:
            grid_sum += djisktra(grid, sg[0], sg[1])

        instr.append(grid_sum)

    print(math.prod(instr))

def q2(grids):
    print()


def find_start_goal(grid):
    grid_width = len(grid[0])
    grid_str = "".join(row for row in grid)
    start_positions = [divmod(x.start(), grid_width) for x in re.finditer(r"@", grid_str)]
    goal_positions = [divmod(x.start(), grid_width) for x in re.finditer(r"S", grid_str)]

    return list(zip(start_positions, goal_positions))

def djisktra(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    dist = {start: 0}
    parent: dict[tuple[int, int], tuple[int, int] | None] = {start: None}
    queue = [(0, start)]
    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while queue:
        cost, (r, c) = heapq.heappop(queue)
        if (r, c) == goal:
            break
        if cost > dist.get((r, c), float("inf")):
            continue

        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            if grid[nr][nc] == "#":
                continue

            new_cost = cost + 1
            if new_cost < dist.get((nr, nc), float("inf")):
                dist[(nr, nc)] = new_cost
                parent[(nr, nc)] = (r, c)
                heapq.heappush(queue, (new_cost, (nr, nc)))

    if goal not in parent:
        return 0

    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]

    path.reverse()
    return(dist[goal])


with open(Path(__file__).parent / "input_01.txt", "r") as file:
    grids = []

    grid = []
    for line in file:
        if line != "\n":
            grid.append(line.rstrip("\n"))
        else:
            grids.append(grid)
            grid = []

    grids.append(grid)

q1(grids)
