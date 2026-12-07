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

# print('\n'.join(lines))
print()

coordinates = {}
solved = set()

for line in lines:
    spl = line.split()
    coordinates[spl[0]] = ' '.join(spl[1:])

modified = True
runs = 1
while modified:
    modified = False
    print("Run", runs)
    runs += 1
    for key, value in coordinates.items():
        if type(value) == tuple: continue
        elif value.startswith("is at"):
            coords = re.findall(r"\d+", value)
            coords = tuple(map(int, coords))
            coordinates[key] = coords
            solved.add(key)
            modified = True
        elif re.search(r"^is [+-]", value):
            origin_name = re.findall(r"\w+$", value)[0]
            if origin_name in solved:
                origin = coordinates[origin_name]
                offset = re.findall(r"[-+]\d+", value)
                offset = tuple(map(int, offset))
                newpoint = (origin[0] + offset[0], origin[1] + offset[1])
                coordinates[key] = newpoint
                solved.add(key)
                modified = True
        elif "between" in value:
            values = re.findall(r"[A-Z]+", value)
            if values[0] in solved and values[1] in solved:
                a = coordinates[values[0]]
                b = coordinates[values[1]]
                newx = (a[0] + b[0]) // 2
                newy = (a[1] + b[1]) // 2
                coordinates[key] = (newx, newy)
                solved.add(key)
                modified = True
        else:
            print("Unknonw value:")
            print(value)

for key, value in coordinates.items():
    print(f"{key} {value}")
sys.exit()
shovel = coordinates["SHOVEL"]
print("Shovel location part 1:")
print(f"{shovel[0]},{shovel[1]}")

while True:
    s = input("> ")
    if not s: break
    try:
        val = coordinates[s]
        print(val)
    except KeyError:
        print(s, "not found")

X = coordinates["X"]
print("X location part 2:")
print(f"{X[0]},{X[1]}")
