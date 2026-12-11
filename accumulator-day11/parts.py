import re
import sys

from pyroaring import BitMap64


class SignedBitMap64:
    def __init__(self):
        self._bitmap = BitMap64()

    @staticmethod
    def _encode(n):
        if not -(1 << 63) <= n < (1 << 63):
            raise OverflowError("Not a signed 64-bit integer")
        return n + (1 << 63)

    def add(self, n):
        self._bitmap.add(self._encode(n))

    def discard(self, n):
        self._bitmap.discard(self._encode(n))

    def __contains__(self, n):
        return self._encode(n) in self._bitmap

    def __len__(self):
        return len(self._bitmap)

    def __iter__(self):
        return (n - (1 << 63) for n in self._bitmap)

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
        # res = set()
        res = SignedBitMap64()
        if not upper and not lower:
            for t in targets:
                res.add(op(const, t))
            del targets
            return res

        if upper:
            for t in targets:
                if t >= upper:
                    res.add(t)
                acc = op(const, t)
                if acc < upper:
                    res.add(acc)
        if lower:
            for t in targets:
                if t <= lower:
                    res.add(t)
                acc = op(const, t)
                if acc > lower:
                    res.add(acc)

        del targets
        return res

    program.append((res, inverse, line))

# Part 1
acc = 2026
for p in program:
    acc = p[0](acc)
print("Part 1:")
print(acc)

# Part 2

targets = SignedBitMap64()
targets.add(2026)
p_len = len(program)
for i, p in enumerate(program[::-1]):
    print(f"instr {i+1} of {p_len}")
    print(p[2])

    result = p[1](targets)
    targets = result

    print(f"{len(targets)} targets\n")
    for t in targets:
        print("\t", t)
    input()

print("Part 2:")
print(len(targets))






