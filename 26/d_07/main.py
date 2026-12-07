import re
from pathlib import Path

unresolved = []

def q1(lines, coords):
    traverse("SHOVEL", lines, coords)
    print("q1: ", coords["SHOVEL"])

def q2(lines, coords):
    for line in lines:
        traverse(line, lines, coords)

    print("X: ", coords["X"])

def traverse(node: str, lines: dict[str, list[str]], coords: dict[str, list[int]]) -> list[int] | None:
    if node in coords:
        return coords[node]

    for line in lines.get(node, []):
        try:
            if "between" in line:
                a, b = check_between(line)
                pos_a = traverse(a, lines, coords)
                pos_b = traverse(b, lines, coords)

                if pos_a is None or pos_b is None:
                    continue

                coords[node] = [int((pos_a[0] + pos_b[0]) / 2), int((pos_a[1] + pos_b[1]) / 2)]
                return coords[node]

            elif "from" in line:
                dx, dy, ref_node = check_from(line)
                pos_ref = traverse(ref_node, lines, coords)

                if pos_ref is None:
                    continue

                coords[node] = [pos_ref[0] + dx, pos_ref[1] + dy]
                return coords[node]

        except (ValueError, KeyError, IndexError)  as e:
            print("unresolved: ", e)
            unresolved.append(node)
            continue

    return None

def check_between(line):
    a, b = re.findall(r'\b[A-Z]+\b', line)
    return a, b

def check_from(line):
    numbers = re.findall(r'[-+]?\d+', line)
    dx, dy = [int(n) for n in numbers]
    ref_node = re.findall(r'\b[A-Z]+\b', line)[0]
    return dx, dy, ref_node


with open(Path(__file__).parent / "input_01.txt", "r") as file:
    start = {}
    lines = {}
    coords: dict[str, list[int]] = {}

    while line := file.readline().strip():
        if "at" in line:
            node = line.split(" ")[0]
            numbers = re.findall(r'[-+]?\d+', line)
            coords[node] = [int(n) for n in numbers]
        else:
            node, rest = line.split(maxsplit=1)
            lines.setdefault(node, []).append(rest)


q1(lines, coords)
q2(lines, coords)
