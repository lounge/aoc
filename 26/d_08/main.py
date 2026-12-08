import math
import re
from pathlib import Path


def q2(seed, password):
    password[0] = password[0] + 100000000000000
    solve_opt(seed, password)

def q1(seed, password):
    solve_opt(seed, password)

def solve_opt(seed, password):
    start_idx = password[0] - 1
    length = password[1]

    pass_string = "".join(get_char_at(seed, i) for i in range(start_idx, start_idx + length))

    print("PASS:", pass_string)

def get_char_at(seed, idx):
    seed_len = len(seed)
    while idx >= seed_len:
        offset = idx - seed_len
        s = (math.isqrt(8 * offset + 1) - 1) // 2
        block_start = seed_len + (s * (s + 1)) // 2

        prev_len = block_start
        slice_start = min(2 * s, prev_len - 1)
        idx = slice_start - (idx - block_start)
    return seed[idx]


def solve(seed, password):
    chars = list(seed)
    chars.append(chars[0])
    seed_len = len(chars)
    pass_max_len = password[0] + password[1]

    start = 1
    end = 3
    while seed_len <= pass_max_len:
        chars.extend(chars[end-1:start-1:-1])
        seed_len += end - start
        start += 1
        end = 2 * start + 1

    print("PASS: ", "".join(chars)[password[0]-1:password[0]-1 + password[1]])

with open(Path(__file__).parent / "input_01.txt", "r") as file:
    seed = ""
    password = []

    while line := file.readline().strip():
        if "Seed" in line:
            seed = line.split(" ")[1]
        else:
            number = re.findall(r'\d+', line)[0]
            password.append(int(number))

q1(seed, password)
q2(seed, password)
