import sys

filename = "sample.txt"

try:
    filename = sys.argv[1]
except IndexError:
    pass

lines = []
try:
    with open(filename, "r") as file:
        lines = [list(l.strip()) for l in file]
except FileNotFoundError:
    print(f"File {filename} not found")

for l in lines:
    print(''.join(l))

def at(y, x):
    if x < 0 or y < 0: return "#"
    if x >= len(lines[0]) or y >= len(lines): return "#"
    return lines[y][x]

modified = True
while modified:
    modified = False
    for y in range(len(lines)):
        for x in range(len(lines[y])):

            c = lines[y][x]

            if c != ".": continue

            if y == 0 and x == 0:
                lines[y][x] = "F"
                modified = True
            if y == len(lines)-1 and x == 0:
                lines[y][x] = "L"
                modified = True
            if y == len(lines)-1 and x == len(lines[y])-1:
                lines[y][x] = "J"
                modified = True
            if y == 0 and x == len(lines[y])-1:
                lines[y][x] = "7"
                modified = True

            left = at(y, x-1)
            right = at(y, x+1)
            top = at(y-1, x)
            bot = at(y+1, x)

            # -
            if left in "-LF" and right in "-J7":
                lines[y][x] = "-"
                modified = True
            # |
            if top in "|7F" and bot in "|LJ":
                lines[y][x] = "|"
                modified = True
            # J
            if left in "-LF" and top in "|7F":
                lines[y][x] = "J"
                modified = True
            # L
            if right in "-J7" and top in "|7F":
                lines[y][x] = "L"
                modified = True
            # 7
            if left in "-LF" and bot in "|LJ":
                lines[y][x] = "7"
                modified = True
            # F
            if bot in "|LJ" and right in "-J7":
                lines[y][x] = "F"
                modified = True


print()
for l in lines:
    print(''.join(l))
