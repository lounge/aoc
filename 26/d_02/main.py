import os
import sys
from itertools import cycle, islice

pattern = ['r', 'o', 'y', 'g', 'b', 'v']

def q1(chars):
    print(calc_steps(chars))

def q2(list):
    first = list[0]

    order_map = {char: idx for idx, char in enumerate(pattern)}

    matches = [c for c in list if c == first]
    others = [c for c in list if c != first]

    sorted_others = sorted(others, key=lambda c: order_map.get(c, -1), reverse=True)
    sorted_input = "".join(matches + sorted_others)

    print(calc_steps(sorted_input))

def calc_steps(chars):
    current_idx = 0
    total_steps = 0
    for c in chars:
        steps = 0
        next_idx = pattern.index(c)

        for p in islice(cycle(pattern), current_idx, None):
            if (p == c and steps > 0):
                break

            steps += 1

        current_idx = next_idx
        total_steps += steps
    return total_steps

with open(os.path.join(sys.path[0], "input_01.txt"), "r") as file:
    chars = []
    while line := file.read():
        chars = [char for char in line.strip()]

q1(chars)
q2(chars)
