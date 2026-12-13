from aoclib import bfs, dijkstra, find, grid_steps, path, run, to_grid, unit_cost

MAZE = to_grid([
    "S..#",
    ".#.#",
    ".#..",
    "...E",
])


def test_bfs_on_grid():
    start, goal = find(MAZE, "S"), find(MAZE, "E")
    dist = bfs(start, grid_steps(MAZE))
    assert dist[start] == 0
    assert dist[goal] == 6
    assert (0, 3) not in dist  # walls are never entered


def test_bfs_stops_at_goal_and_reports_unreachable():
    start = find(MAZE, "S")
    dist = bfs(start, grid_steps(MAZE), goal=(0, 1))
    assert dist[(0, 1)] == 1
    assert (3, 3) not in dist

    boxed = to_grid(["S#E"])
    assert (0, 2) not in bfs((0, 0), grid_steps(boxed), goal=(0, 2))


def test_bfs_on_abstract_states():
    # fewest "+1" / "*2" presses to get from 1 to 10: 1 2 4 5 10
    dist = bfs(1, lambda n: [m for m in (n + 1, n * 2) if m <= 10], goal=10)
    assert dist[10] == 4


def test_dijkstra_prefers_cheaper_longer_route():
    graph = {"a": [("b", 10), ("c", 1)], "c": [("d", 1)], "d": [("b", 1)], "b": []}
    dist, parent = dijkstra("a", lambda n: graph[n])
    assert dist["b"] == 3
    assert path(parent, "b") == ["a", "c", "d", "b"]
    assert path(parent, "zzz") == []


def test_dijkstra_matches_bfs_with_unit_costs():
    start, goal = find(MAZE, "S"), find(MAZE, "E")
    dist, parent = dijkstra(start, unit_cost(grid_steps(MAZE)), goal=goal)
    assert dist[goal] == 6
    route = path(parent, goal)
    assert route[0] == start and route[-1] == goal and len(route) == 7


def test_dijkstra_with_uncomparable_nodes():
    a, b, c = object(), object(), object()
    graph = {a: [(b, 1), (c, 1)], b: [], c: []}
    dist, _ = dijkstra(a, lambda n: graph[n])
    assert dist[b] == dist[c] == 1


def test_run_gives_each_part_its_own_copy(capsys):
    def q1(g):
        g[0][0] = "X"
        return 1

    def q2(g):
        return g[0][0]

    run(q1, q2, data=[["a"]])
    out = capsys.readouterr().out
    assert "q1: 1" in out and "q2: a" in out
