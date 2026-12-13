"""Scaffold a new day:  python new_day.py YEAR DAY   (e.g. python new_day.py 26 13)"""

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).parent


def main() -> None:
    if len(sys.argv) != 3 or not all(a.isdigit() for a in sys.argv[1:]):
        raise SystemExit(__doc__)

    year, day = int(sys.argv[1]) % 100, int(sys.argv[2])
    if not 1 <= day <= 25:
        raise SystemExit(f"day must be 1-25, got {day}")

    folder = ROOT / f"{year:02d}" / f"d_{day:02d}"
    if folder.exists():
        raise SystemExit(f"{folder.relative_to(ROOT)} already exists, not touching it")

    folder.mkdir(parents=True)
    shutil.copy(ROOT / "template" / "main.py", folder / "main.py")
    (folder / "input_01.txt").touch()
    (folder / "input_test.txt").touch()
    print(f"created {folder.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
