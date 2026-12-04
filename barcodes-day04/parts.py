import itertools
import sys

filename = "sample.txt"

try:
    filename = sys.argv[1]
except IndexError:
    pass

codes = []
try:
    with open(filename, "r") as file:
        codes = [l.strip().replace('?', '.') for l in file]
except FileNotFoundError:
    print(f"File {filename} not found")

prnt = print
if len(sys.argv) >= 3:
    prnt = lambda o:o

def merge(code, comb):
    res = ""
    ind = 0
    for i in range(len(code)):
        if code[i] == ".":
            res += comb[ind]
            ind += 1
        else: res += code[i]
    return res

codes = list(filter(lambda l: len(l.strip()) != 0, codes))

def part1_bruteforce():
    res = 0
    for code in codes:
        prnt("code: " + code)
        if (code == '.' * len(code)):
            res += 1
            continue
        combs = list(itertools.product("roygbv", repeat=code.count(".")))
        # print(combs)
        shortest_comb_len = len(code)
        shortest_patt = code
        for c in combs:
            merged = merge(code, c)
            # print(merged)
            shortest = len(merged)
            p = ""
            for length in range(len(merged)+1):
                pattern = merged[:length]
                if merged == (pattern * len(merged))[:len(merged)]:
                    # print(f"{merged} is {pattern} repeated")
                    # shortest = min(shortest, length)
                    if length < shortest:
                        shortest = length
                        p = pattern
            # shortest_comb_len = min(shortest_comb_len, shortest)
            if shortest < shortest_comb_len:
                shortest_comb_len = shortest
                shortest_patt = p
        res += shortest_comb_len
        prnt(f"\tpattern: {shortest_patt}")
    return res

def check(code):
    prnt(code)
    for length in range(6, len(code)+1):
        pattern = code[:length]
        fullpattern = (pattern * len(code))[:len(code)]
        prnt("\n" + code + f" (len {length}")
        prnt(fullpattern)

        broken = False
        for i in range(len(code)):
            if fullpattern[i] != "." and code[i] != ".":  # noqa: SIM102
                if fullpattern[i] != code[i]:
                    broken = True
                    break # EI SOVI

        if broken:
            prnt(" X")
        else:
            prnt(" :)")
            return length
    return 0


def part2():
    code = ''.join(codes)
    return check(code)

def part1_broken():
    result = 0
    for code in codes:
        if len(code.strip()) == 0: continue
        result += check(code)
    return result


print("Part 1:")
print(part1_bruteforce())
# exit()

print("Part 2:")
print(part2())
