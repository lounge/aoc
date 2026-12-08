import math
import os
import sys
from itertools import groupby

with open(os.path.join(sys.path[0], "input_01.txt"), "r") as file:
    numbers = []

    while line := file.readline():
        while line := file.readline():
            numbers.append(int(line.strip()))

grouped = ([(el, len(list(group))) for el, group in groupby(sorted(numbers))])
sorted = sorted(grouped, key=lambda x: x[1], reverse=True)

print("q1:", math.prod(x[0] for x in sorted[:3]))
print("q2:", math.prod(x[0] for x in sorted[-3:]))
