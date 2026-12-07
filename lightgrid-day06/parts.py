import math
from os import walk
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

class Con:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def __str__(self) -> str:
        return f"({self.a} - {self.b})"
    def __hash__(self) -> int:
        a = self.a
        b = self.b
        return hash((a,b) if a <= b else (b, a))
    def has(self, v: int) -> int:
        return (self.a == v) or (self.b == v)

print(lines)
ids = set()
con_pairs: set[Con] = set()


for line in lines:
    spl1 = line.split("-")
    spl2 = spl1[1].split(",")

    source = int(spl1[0])
    dests = list(map(int, spl2))

    print(f"Connection from {source} to:")
    ids.add(source)
    for d in dests:
        print(f"\t{d}")
        con_pairs.add(Con(source, d))
        ids.add(d)
    print()

connections: dict[int, list[int]] = {c: [] for c in ids}

for c in con_pairs:
    connections[c.a].append(c.b)
    connections[c.b].append(c.a)

print(connections)

max_conn_count = max(map(len, connections.values()))

corners = []

for source, dests in connections.items():
    if len(dests) == max_conn_count:
        print(f"Max conns from {source} ({len(dests)})")
    else:
        print(f"    conns from {source}: {len(dests)}")

    if len(dests) == 2:
        corners.append(source)

print(corners)
print(len(ids))

def get_distance(current, target, visited: list[int], distance):
    # print("| " * distance, end="")
    # print(f"going from {current} to {target}")
    if current == target: return (True, distance)
    # if current in visited: return (False, 0)

    found = False
    res = len(ids)
    for neighbor in connections[current]:
        if neighbor in visited: continue
        found, vist = get_distance(neighbor, target, visited + [current], distance+1)
        if found and vist > 0:
            res = min(res, vist)

    return found, res


for id in ids:
    for corner in corners:
        print(f"Distance from {id} to {corner}:")
        found, distance = get_distance(id, corner, [], 0)
        print(distance)

