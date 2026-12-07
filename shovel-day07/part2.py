import re
import sys

filename = "sample.txt"

try:
    filename = sys.argv[1]
except IndexError:
    pass

lines = []
try:
    with open(filename, "r") as file:
        lines = [l.strip() for l in file]
except FileNotFoundError:
    print(f"File {filename} not found")

checked = set()

def find(target):
    res = []
    for line in lines:
        if f" {target} " in f" {line} ":
            res.append(line)
    return res


def check(target):
    lines = find(target)
    checked.add(target)
    print('\n'.join(lines))
    print()
    for line in lines:
        parts = re.findall(r"[A-Z]+", line)
        # print(parts)
        for part in parts:
            if part in checked: continue
            print("Going to check " + part)
            print("--------------")
            check(part)

check("X")

