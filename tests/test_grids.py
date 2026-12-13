import pytest

from aoclib import (
    DIRS4, DIRS8, OPPOSITE, UDLR,
    cells, find, find_all, get, in_bounds, manhattan, neighbors,
    to_grid, turn_left, turn_right,
)

G = to_grid(["S.#", "..#", "#.E"])


def test_direction_tables_agree():
    assert set(DIRS4) == set(UDLR.values())
    assert set(DIRS4) <= set(DIRS8) and len(set(DIRS8)) == 8
    for name, (dr, dc) in UDLR.items():
        assert UDLR[OPPOSITE[name]] == (-dr, -dc)


def test_turning():
    up, right, down, left = UDLR["U"], UDLR["R"], UDLR["D"], UDLR["L"]
    assert [turn_right(d) for d in (up, right, down, left)] == [right, down, left, up]
    assert [turn_left(d) for d in (up, left, down, right)] == [left, down, right, up]
    # DIRS4 is in clockwise order, so the next entry is a right turn
    assert all(turn_right(DIRS4[i]) == DIRS4[(i + 1) % 4] for i in range(4))


def test_bounds_and_get():
    assert in_bounds(G, 0, 0) and in_bounds(G, 2, 2)
    assert not in_bounds(G, -1, 0) and not in_bounds(G, 0, -1)
    assert not in_bounds(G, 3, 0) and not in_bounds(G, 0, 3)
    assert get(G, 2, 2) == "E"
    assert get(G, -1, 0) is None  # no wrap-around via negative index
    assert get(G, 9, 9, "#") == "#"


def test_neighbors_at_corner_edge_and_centre():
    assert sorted(neighbors(G, 0, 0)) == [(0, 1), (1, 0)]
    assert sorted(neighbors(G, 0, 1)) == [(0, 0), (0, 2), (1, 1)]
    assert len(list(neighbors(G, 1, 1))) == 4
    assert len(list(neighbors(G, 1, 1, DIRS8))) == 8
    assert sorted(neighbors(G, 2, 2, DIRS8)) == [(1, 1), (1, 2), (2, 1)]


def test_find_and_cells():
    assert find(G, "S") == (0, 0)
    assert find(G, "E") == (2, 2)
    with pytest.raises(ValueError):
        find(G, "?")
    assert find_all(G, "#") == [(0, 2), (1, 2), (2, 0)]
    assert list(cells(G))[:3] == [(0, 0, "S"), (0, 1, "."), (0, 2, "#")]


def test_manhattan():
    assert manhattan((0, 0), (2, 2)) == 4
    assert manhattan((3, -1), (-1, 2)) == 7
