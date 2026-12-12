import operator
import re
from pathlib import Path

operators = {
    "+": operator.add,
    "-": operator.sub,
    "<": operator.lt,
    ">": operator.gt,
}

def q1(ops):
    print(run_program(ops, 2026))

def q2(ops, ):
    print(run_program(ops, 412))

def run_program(ops, acc):
    for op in ops:
        left, op_str, right = None, None, None
        guard_op, guard_val = None, None

        if len(op[0]) == 3:
            left, op_str, right = op[0]
        else:
            left, op_str, right = op[0][0]
            guard_op, guard_val = op[0][1]

        val1 = acc if left == "acc" else int(left)
        val2 = acc if right == "acc" else int(right)

        if (guard_op is not None and guard_val is not None
            and operators[guard_op](acc, int(guard_val))
            or guard_op is None and  guard_val is None):
             acc = operators[op_str](val1, val2)

    return acc

with open(Path(__file__).parent / "input_test.txt", "r") as file:
    ops = []
    acc_pattern = r"(-?\d+|acc)\s([+-])\s(-?\d+|acc)"
    guard_pattern = r"acc\s([<>])\s(-?\d+)"
    for line in file:
        acc_matches = re.findall(acc_pattern, line)
        guard_matches = re.findall(guard_pattern, line)

        if len(guard_matches) > 0:
            ops.append(list(zip(acc_matches, guard_matches)))
        else:
            ops.append(acc_matches)

q1(ops)
q2(ops)
