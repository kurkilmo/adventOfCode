import sys

from termcolor import colored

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

trees = []

for y in range(len(lines)):
    for x in range(len(lines[y])):
        if lines[y][x] == "#":
            trees.append((x, y))

# print(trees)

squares = 0

# PART 1
for index, tree in enumerate(trees):
    # Check top right
    for t2 in trees[index+1:]:
        if t2[1] == tree[1]:
            Δ = t2[0] - tree[0]
            # print(Δ)
            is_square = True

            try:
                # Bot right
                is_square &= (lines[t2[1]+Δ][t2[0]] == "#")

                # Bot left
                is_square &= (lines[t2[1]+Δ][tree[0]] == "#")
            except IndexError: continue

            if is_square: squares += 1
        else: continue



print("\nPart 1 squares:")
print(squares)

def mut(input, index):
    return input[:index] + colored("█", "red") + input[index+1:]

def visualize(tree, Δx, Δy):
    forest = lines.copy()
    forest[tree[1]] = mut(forest[tree[1]], tree[0])
    forest[tree[1]+Δy] = mut(forest[tree[1]+Δy], tree[0]+Δx)
    forest[tree[1]+Δy+Δx] = mut(forest[tree[1]+Δy+Δx], tree[0]+Δx-Δy)
    forest[tree[1]+Δx] = mut(forest[tree[1]+Δx], tree[0]-Δy)
    print("\n".join([s.replace(".", " ") for s in forest]))

def check(arr, y, x):
    if x < 0 or y < 0:
        raise IndexError
    return arr[y][x] == "#"


# PART 2
squares = 0
for index, tree in enumerate(trees):
    # Check top right
    for t2 in trees[index+1:]:
        if (t2[0] <= tree[0]) or (t2[1] < tree[1]): continue
        Δx = abs(t2[0] - tree[0])
        Δy = abs(t2[1] - tree[1])
        # print(Δ)
        is_square = True

        try:
            # Bot right
            is_square &= check(lines, t2[1]+Δx, t2[0]-Δy)

            # Bot left
            is_square &= check(lines, tree[1]+Δx, tree[0]-Δy)
        except IndexError: continue

        if is_square:
            print(f"Square from {tree} and {t2}")
            visualize(tree, Δx, Δy)
            input()
            squares += 1

print("\nPart 2 squares:")
print(squares)
