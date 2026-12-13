"""Character-grid helpers.

One convention throughout: a position is ``(row, col)``, a direction is
``(drow, dcol)``, and row grows downward. A grid is anything indexable as
``g[row][col]`` (list of lists, or list of strings if it is read-only).
"""

from collections.abc import Iterable, Iterator, Sequence

Pos = tuple[int, int]
Grid = Sequence[Sequence[str]]

# Clockwise, starting up: turning right is the next entry.
DIRS4: list[Pos] = [(-1, 0), (0, 1), (1, 0), (0, -1)]
# Clockwise, starting up; every second entry (from index 1) is a diagonal.
DIRS8: list[Pos] = [(-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1)]

UDLR: dict[str, Pos] = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPPOSITE: dict[str, str] = {"U": "D", "D": "U", "L": "R", "R": "L"}


def to_grid(rows: Iterable[str]) -> list[list[str]]:
    """Turn lines of text into a mutable grid."""
    return [list(row) for row in rows]


def turn_right(d: Pos) -> Pos:
    """Rotate a direction 90 degrees clockwise."""
    return (d[1], -d[0])


def turn_left(d: Pos) -> Pos:
    """Rotate a direction 90 degrees counter-clockwise."""
    return (-d[1], d[0])


def in_bounds(g: Grid, r: int, c: int) -> bool:
    return 0 <= r < len(g) and 0 <= c < len(g[r])


def get[D](g: Grid, r: int, c: int, default: D = None) -> str | D:
    """Cell at (r, c), or ``default`` when outside the grid."""
    return g[r][c] if in_bounds(g, r, c) else default


def neighbors(g: Grid, r: int, c: int, dirs: Iterable[Pos] = DIRS4) -> Iterator[Pos]:
    """In-bounds positions next to (r, c). Pass ``DIRS8`` to include diagonals."""
    for dr, dc in dirs:
        nr, nc = r + dr, c + dc
        if in_bounds(g, nr, nc):
            yield (nr, nc)


def cells(g: Grid) -> Iterator[tuple[int, int, str]]:
    """Every cell as ``(row, col, char)``."""
    for r, row in enumerate(g):
        for c, ch in enumerate(row):
            yield r, c, ch


def find_all(g: Grid, ch: str) -> list[Pos]:
    """Positions of every cell equal to ``ch``, in reading order."""
    return [(r, c) for r, c, cell in cells(g) if cell == ch]


def find(g: Grid, ch: str) -> Pos:
    """Position of the first cell equal to ``ch``.

    Raises ValueError when there is none; use :func:`find_all` if the
    marker may be absent.
    """
    for r, c, cell in cells(g):
        if cell == ch:
            return (r, c)
    raise ValueError(f"no {ch!r} in grid")


def manhattan(a: Pos, b: Pos) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def show(g: Grid) -> None:
    """Print the grid, for debugging."""
    print("\n".join("".join(row) for row in g))
