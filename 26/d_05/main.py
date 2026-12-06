import re
from collections import deque
from itertools import chain, product
from pathlib import Path

buttons  = []

def q1(buttons):
    vals = []

    unique_buttons = list(dict.fromkeys(buttons))

    all_combos = list(
        chain.from_iterable(product(unique_buttons, repeat=r) for r in range(1, 4))
    )

    for cmb in all_combos:
        val = 0
        for btn in cmb:
            val = press(btn, val)
        vals.append(int(val))

    print(sum(set(vals)))


def q2(buttons):
    # BFS
    visited: dict[int, tuple[str, ...]] = {0: ()}
    queue: deque[tuple[int, tuple[str, ...]]] = deque([(0, ())])

    while queue:
        current_val, path = queue.popleft()

        for btn in buttons:
            next_val = press(btn, current_val)

            if next_val is not None and 0 <= next_val <= 9999 and next_val not in visited:
                new_path = path + (btn,)
                visited[next_val] = new_path
                queue.append((next_val, new_path))

    nums = {num: seq for num, seq in visited.items() if 0 <= num <= 9999}
    print(sum(nums.keys()))


def press(btn, val) -> int :
    mul_div_m = re.fullmatch(r"([*/]?)(\d+)", btn)
    replace_m = re.fullmatch(r"(\d+)->(\d+)", btn)

    if mul_div_m and mul_div_m.group(1) == "*":
        number = int(mul_div_m.group(2))
        val = int(val) * number
    elif mul_div_m and mul_div_m.group(1) == "/":
        if val != 0:
            val = int(val) / int(mul_div_m.group(2))
    elif mul_div_m:
        number = int(mul_div_m.group(2))
        if val == 0:
            val = number
        else:
            val = str(val) + str(number)
    elif replace_m:
        num1 = replace_m.group(1)
        num2 = replace_m.group(2)
        val = str(val).replace(num1, num2)
    elif btn.startswith("b"):
        if len(str(val)) == 1:
            val = 0
        else:
            val = str(val)[:-1]
    elif btn.startswith("o"):
        val = oct(int(val))[2:]

    return int(val)



with open(Path(__file__).parent / "input_01.txt", "r") as file:
    while line := file.readline().strip():
        buttons = line.replace('[', '').replace(']', '').split(' ')

q1(buttons)
q2(buttons)
