"""Shortest-path searches over any hashable state.

The searches only need a ``neighbors(node)`` function, so they work for
grid positions and for abstract states (a number, a tuple, ...) alike.
"""

import heapq
from collections import deque
from collections.abc import Callable, Hashable, Iterable
from itertools import count

from .grids import DIRS4, Grid, Pos, neighbors as grid_neighbors


def bfs[N: Hashable](
    start: N, neighbors: Callable[[N], Iterable[N]], goal: N | None = None
) -> dict[N, int]:
    """Step counts from ``start`` to every reachable node.

    ``neighbors(node)`` yields the nodes one step away. With ``goal`` the
    search stops as soon as the goal's distance is known; check
    ``goal in dist`` to see whether it was reached.
    """
    dist: dict[N, int] = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node == goal:
            break
        for nxt in neighbors(node):
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist


def dijkstra[N: Hashable](
    start: N, neighbors: Callable[[N], Iterable[tuple[N, int]]], goal: N | None = None
) -> tuple[dict[N, int], dict[N, N | None]]:
    """Cheapest costs from ``start``; returns ``(dist, parent)``.

    ``neighbors(node)`` yields ``(next_node, cost)`` pairs with cost >= 0.
    ``parent`` feeds :func:`path`. With ``goal`` the search stops once the
    goal is settled; check ``goal in dist`` to see whether it was reached.
    """
    dist: dict[N, int] = {start: 0}
    parent: dict[N, N | None] = {start: None}
    tie = count()  # keeps the heap from ever comparing two nodes
    heap = [(0, next(tie), start)]
    while heap:
        cost, _, node = heapq.heappop(heap)
        if cost > dist[node]:
            continue
        if node == goal:
            break
        for nxt, step in neighbors(node):
            new_cost = cost + step
            if nxt not in dist or new_cost < dist[nxt]:
                dist[nxt] = new_cost
                parent[nxt] = node
                heapq.heappush(heap, (new_cost, next(tie), nxt))
    return dist, parent


def path[N: Hashable](parent: dict[N, N | None], goal: N) -> list[N]:
    """Nodes from the start to ``goal``, using ``parent`` from :func:`dijkstra`.

    Returns an empty list when the goal was never reached.
    """
    if goal not in parent:
        return []
    out: list[N] = []
    node: N | None = goal
    while node is not None:
        out.append(node)
        node = parent[node]
    out.reverse()
    return out


def grid_steps(g: Grid, walls: str = "#", dirs: Iterable[Pos] = DIRS4) -> Callable[[Pos], list[Pos]]:
    """Neighbors function for walking a grid without entering ``walls``.

        dist = bfs(start, grid_steps(g))
    """
    dirs = list(dirs)

    def step(pos: Pos) -> list[Pos]:
        return [(r, c) for r, c in grid_neighbors(g, pos[0], pos[1], dirs) if g[r][c] not in walls]

    return step


def unit_cost[N: Hashable](neighbors: Callable[[N], Iterable[N]]) -> Callable[[N], list[tuple[N, int]]]:
    """Adapt a plain neighbors function for :func:`dijkstra` (every step costs 1)."""
    return lambda node: [(nxt, 1) for nxt in neighbors(node)]
