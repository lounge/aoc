"""Reading puzzle input that sits next to the calling script.

Every reader takes the caller's ``__file__``:

    data = lines(__file__)

Which file is read is decided on the command line, so the script never
needs editing to switch between the example and the real input:

    python main.py              -> input_01.txt
    python main.py --test       -> input_test.txt   (also -t)
    python main.py --input NAME -> NAME
"""

import re
import sys
from pathlib import Path

from .grids import to_grid

REAL = "input_01.txt"
TEST = "input_test.txt"


def _input_name() -> str:
    argv = sys.argv[1:]
    if "--input" in argv:
        i = argv.index("--input")
        if i + 1 >= len(argv):
            raise SystemExit("--input needs a file name")
        return argv[i + 1]
    if "--test" in argv or "-t" in argv:
        return TEST
    return REAL


def read(file: str, name: str | None = None) -> str:
    """Whole input as one string, without trailing newlines.

    Leading whitespace is kept, since some puzzles use it for layout.
    """
    path = Path(file).parent / (name or _input_name())
    return path.read_text().rstrip("\n")


def lines(file: str, name: str | None = None) -> list[str]:
    """Input as a list of lines (blank lines kept)."""
    return read(file, name).split("\n")


def blocks(file: str, name: str | None = None) -> list[list[str]]:
    """Input split on blank lines; each block is a list of lines."""
    text = read(file, name).strip("\n")
    return [b.split("\n") for b in re.split(r"\n(?:[ \t]*\n)+", text) if b]


def grid(file: str, name: str | None = None) -> list[list[str]]:
    """Input as a mutable character grid, indexed ``g[row][col]``."""
    return to_grid(lines(file, name))


def ints(s: str) -> list[int]:
    """All integers in ``s``, keeping minus signs: ``"x=-3, y=4"`` -> [-3, 4]."""
    found: list[str] = re.findall(r"-?\d+", s)
    return [int(n) for n in found]


def uints(s: str) -> list[int]:
    """All unsigned integers in ``s``: ``"3-5"`` -> [3, 5] (the dash is a separator)."""
    found: list[str] = re.findall(r"\d+", s)
    return [int(n) for n in found]
