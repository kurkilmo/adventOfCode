import os
import sys

filename = "sample.txt"
termwidth = os.get_terminal_size().columns

try:
    filename = sys.argv[1]
except IndexError:
    pass

program = ""
try:
    with open(filename, "r") as file:
        program = file.readline().strip()
except FileNotFoundError:
    program = sys.argv[1]


print("Program:")
print(program)
print()

pattern = "roygbv" * len(program)

def execute(program: str):
    pos = 0

    print(pattern[:termwidth])
    print(" " * (pos) + "^")
    print()

    for c in program:
        pos = pattern.index(c, pos+1)

        if pos >= termwidth:
            continue

        print(pattern[:termwidth])
        print((" " * (pos) + "^")[:termwidth])
        print()

    return pos

# Part 1
pos = execute(program)
print("Part1:")
print(pos)

# Part 2
program2 = ""
for c in "rvbgyo":
    program2 += c * program.count(c)

pos = execute(program2)
print("Part 2 program:")
print(program2)
print("Part 2 distance:")
print(pos)
