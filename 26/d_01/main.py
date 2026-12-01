import os, sys, re
from itertools import groupby
import math

def q1(list):
    print(list)

def q2(list):
    print(list)

with open(os.path.join(sys.path[0], "input_01.txt"), "r") as file:
    numbers = []

    while line := file.readline():
        while line := file.readline():
            d = re.findall(r"\d+", line.strip())
            numbers.append(int(d[0]))
            # print(numbers)

grouped = ([(el, len(list(group))) for el, group in groupby(sorted(numbers))])
sorted = sorted(grouped, key=lambda student: student[1], reverse=True)

q1(math.prod(x[0] for x in sorted[:3]))
q2(math.prod(x[0] for x in sorted[-3:]))
