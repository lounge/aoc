from pathlib import Path


def q1(codes):
    sum = 0
    for code in codes:
        instr = find(code)
        sum += instr

    print(sum)

def q2(codes):
    print(find("".join(codes)))


def find(code: str):
    code_len = len(code)

    for k in range(1, code_len + 1):
        pattern = []
        valid = True

        for offset in range(k):
            chars = {code[i] for i in range(offset, code_len, k) if code[i] != "?"}

            if len(chars) > 1:
                valid = False
                break

            pattern.append(chars.pop() if chars else "?")

        if valid:
            return len(pattern)

    return len(code)


with open(Path(__file__).parent / "input_01.txt", "r") as file:
    barcodes = []

    while line := file.readline().strip():
        barcodes.append(line)

q1(barcodes)
q2(barcodes)
