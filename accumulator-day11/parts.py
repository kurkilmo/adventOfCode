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
        lines = [line.strip() for line in file]
except FileNotFoundError:
    print(f"File {filename} not found")

def rmin(r: range):
    return r[0]
def rmax(r: range):
    return r[len(r)-1]


# (function, inverse, string)
program = []

for line in lines:
    operation = lambda acc,c: acc
    inv_op = lambda op,target: op
    if "+" in line:
        operation = lambda acc,c: acc + c
        inv_op = lambda op,target: target - op
    elif "-" in line:
        operation = lambda acc,c: c - acc
        inv_op = lambda op,target: op - target

    consts = re.findall(r"-?\d+", line)
    to_add = int(consts[0])
    upper_lim = 0
    lower_lim = 0
    if ">" in line:
        lower_lim = int(consts[1])
    elif "<" in line:
        upper_lim = int(consts[1])

    def res(acc, op=operation, const=to_add,
            upper=upper_lim, lower=lower_lim):
        do = not upper and not lower

        if not do:
            if upper:
                do = acc < upper
            if lower:
                do = acc > lower

        if do:
            return op(acc, const)
        return acc

    def inverse(targets, op=inv_op, const=to_add,
                upper=upper_lim, lower=lower_lim):
        res = set()

        for r in targets:
            mn = rmin(r)
            mx = rmax(r)

            _acc_min = op(const, mn)
            _acc_max = op(const, mx)

            acc_min = min(_acc_min, _acc_max)
            acc_max = max(_acc_min, _acc_max)
            acc_r = range(acc_min, acc_max+1)

            if not upper and not lower:
                res.add(acc_r)

            if upper:
                # if t >= upper:
                #     res.add(t)
                if mn > upper:
                    res.add(r)
                if upper in r:
                    res.add(range(upper, mx+1))

                # acc = op(const, t)
                # if acc < upper:
                #     res.add(acc)
                if acc_max < upper:
                    res.add(acc_r)
                if upper in acc_r:
                    res.add(range(acc_min, upper+1))

            if lower:
                # if t <= lower:
                #     res.add(t)

                if mx < lower:
                    res.add(r)
                if lower in r:
                    res.add(range(mn, lower+1))

                # acc = op(const, t)
                # if acc > lower:
                #     res.add(acc)
                if acc_min > lower:
                    res.add(acc_r)
                if lower in acc_r:
                    res.add(range(lower, acc_max+1))

        list_res = list(res)
        # print("st")
        # list_res.sort(key=rmin)
        # print("se")
        print(f"merging {len(list_res)} ranges")

        # for i in range(len(list_res)-1):
        #     a = list_res[i]
        #     b = list_res[i+1]
        #     if rmax(a) == rmin(b)-1:
        #         res.remove(a)
        #         res.remove(b)
        #         res.add(range(rmin(a), rmax(b)+1))
        for i in range(len(list_res)):
            for j in range(i+1, len(list_res)):
                a = list_res[i]
                b = list_res[j]
                mina = rmin(a)
                minb = rmin(b)
                maxa = rmax(a)
                maxb = rmax(b)
                overlap = (mina in b) or (maxa in b) or (minb in a) or (maxb in a)
                adjacent = (maxa == minb-1) or (maxb == mina-1)
                if overlap or adjacent:
                    mn = min(mina, minb)
                    mx = max(maxa, maxb)
                    res.remove(a)
                    res.remove(b)
                    res.add(range(mn, mx+1))
        print("fin")

        return res

    program.append((res, inverse, line))

# Part 1
acc = 2026
for p in program:
    acc = p[0](acc)
print("Part 1:")
print(acc)

# Part 2
targets = { range(2026, 2027) }
p_len = len(program)
for i, p in enumerate(program[::-1]):
    print(f"instr {i+1} of {p_len}")
    print(p[2])

    targets = p[1](targets)

    print(f"{sum(map(len, targets))} targets")
    print(f"{len(targets)} ranges\n")
    # for r in sorted(targets, key=min):
    #     print(r)
    print()

print("Part 2:")
print(sum(map(len, targets)))






