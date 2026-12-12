from __future__ import annotations

from collections.abc import KeysView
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

class Node:
    def __init__(self, mn:int, mx:int, left = None, right = None):
        self.mn:int = mn
        self.mx:int = mx
        self.left:Node|None = left
        self.right:Node|None = right

    def add(self, mn:int, mx:int):
        if mn >= self.mn and mx <= self.mx: return

        if mx < self.mn:
            if self.left:
                self.left.add(mn, mx)
            else:
                self.left = Node(mn, mx)
            return
        if mn > self.mx:
            if self.right:
                self.right.add(mn, mx)
            else:
                self.right = Node(mn, mx)
            return
        if mn <= self.mx and mx > self.mx:
            if not self.right:
                self.mx = mx
                return
            self.right._merge(mn, mx)

    def _merge(self, mn:int, mx:int):
        pass

    def __contains__(self, n:int):
        return n >= self.mn and n <= self.mx


class Range:
    def __init__(self, start:int, end:int):
        if end < start:
            raise ValueError("start must be lower than end")
        self.start = start
        self.end = end

    def merge(self, other: Range):
        # print(f"Merging {self} with {other}")
        if other.start in self and other.end in self:
            return { self }
        if self.start in other and self.end in other:
            return { other }
        if other.start in self and other.end not in self:
            return { Range(self.start, other.end)}
        if other.start not in self and other.end in self:
            return { Range(other.start, self.end)}

        return { self, other }

    def __contains__(self, n:int):
        res =  n >= self.start and n <= self.end
        # print(f"{n} in {self}? {res}")
        return res

    def __hash__(self) -> int:
        return hash((self.start, self.end))

    def __eq__(self, value: object, /) -> bool:
        if type(value) != type(self): return False
        return self.start == value.start and self.end == value.end

    def __len__(self) -> int:
        return abs(self.end - self.start) + 1

    def __str__(self) -> str:
        return f"({self.start} - {self.end})"


class Ranges:
    def __init__(self, start: Range|None = None) -> None:
        if start:
            self.ranges = { start }
        else:
            self.ranges = set()

    def add(self, new: Range):
        temp = self.ranges.copy()
        if len(temp) == 0:
            self.ranges = { new }
            return

        for r in self.ranges:
            temp.remove(r)
            try:
                temp.remove(new)
            except KeyError: pass
            temp = temp.union(r.merge(new))
        self.ranges = temp

    def __len__(self) -> int:
        return sum(map(len, self.ranges))

    def rangecount(self) -> int:
        return len(self.ranges)

    def __iter__(self):
        self.it = iter(self.ranges)
        return self

    def __next__(self):
        res = next(self.it)
        # print(res)
        return res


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
        res = Ranges()

        for r in targets:
            mn = r.start
            mx = r.end

            _acc_min = op(const, mn)
            _acc_max = op(const, mx)

            acc_min = min(_acc_min, _acc_max)
            acc_max = max(_acc_min, _acc_max)
            acc_r = Range(acc_min, acc_max)

            if not upper and not lower:
                res.add(acc_r)

            if upper:
                # if t >= upper:
                #     res.add(t)
                if mn > upper:
                    res.add(r)
                if upper in r:
                    res.add(Range(upper, mx))

                # acc = op(const, t)
                # if acc < upper:
                #     res.add(acc)
                if acc_max < upper:
                    res.add(acc_r)
                if upper in acc_r:
                    res.add(Range(acc_min, upper))

            if lower:
                # if t <= lower:
                #     res.add(t)

                if mx < lower:
                    res.add(r)
                if lower in r:
                    res.add(Range(mn, lower))

                # acc = op(const, t)
                # if acc > lower:
                #     res.add(acc)
                if acc_min > lower:
                    res.add(acc_r)
                if lower in acc_r:
                    res.add(Range(lower, acc_max))

        return res

    program.append((res, inverse, line))

# Part 1
acc = 2026
for p in program:
    acc = p[0](acc)
print("Part 1:")
print(acc)

# Part 2
targets = Ranges(Range(2026, 2026))
p_len = len(program)
for i, p in enumerate(program[::-1]):
    print(f"instr {i+1} of {p_len}")
    print(p[2])

    targets = p[1](targets)

    print(f"{len(targets)} targets")
    print(f"{targets.rangecount()} ranges\n")
    # for r in sorted(targets, key=min):
    #     print(r)
    print()

print("Part 2:")
print(len(targets))






