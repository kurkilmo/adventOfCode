import itertools
import re
import sys

filename = "sample.txt"

try:
    filename = sys.argv[1]
except IndexError:
    pass

input = ""
try:
    with open(filename, "r") as file:
        input = file.read().strip()
except FileNotFoundError:
    print(f"File {filename} not found")

button_funs = []
button_strs = input.split(" ")

def match(button, pattern):
    return bool(re.search(pattern, button))

for button_str in button_strs:
    print(button_str)

    digits = list(map(int, re.findall(r"\d", button_str)))

    # [A] : append number to result
    if match(button_str, r"\[\d\]"):
        print("Is [A]")
        operand = digits[0]
        def f1(n, A=operand):
            return int(str(n) + str(A))
        button_funs.append(f1)

    # [*A] : Multiply result
    if match(button_str, r"\[\*\d\]"):
        print("Is [*A]")
        operand = digits[0]
        def f2(n, A=operand):
            return n * A
        button_funs.append(f2)

    # [/A] : Divide result (round down)
    if match(button_str, r"\[\/\d\]"):
        print("Is [/A]")
        operand = digits[0]
        def f3(n, A=operand):
            return n // A
        button_funs.append(f3)


    # [A->B] : replace A with B
    if match(button_str, r"\[\d->\d\]"):
        print("Is [A->B]")
        op1 = digits[0]
        op2 = digits[1]
        def f4(n, A=op1, B=op2):
            return int(str(n).replace(str(A),str(B)))
        button_funs.append(f4)

    # [oct] : Octal representation
    if match(button_str, r"\[oct\]"):
        print("Is [oct]")
        def f5(n):
            return int(oct(n)[2:])
        button_funs.append(f5)

    # [bksp] : Remove last digit
    if match(button_str, r"\[bksp\]"):
        print("Is [bksp]")
        def f6(n):
            if len(str(n)) == 1: return 0
            return int(str(n)[:-1])
        button_funs.append(f6)

    print()

button_count = len(button_strs)

# Part 1
indices = list(itertools.product(range(button_count), repeat=3))
numbers = {}

for triplet in indices:
    number = 0
    button_sequence = []
    for index in triplet:
        number = button_funs[index](number)
        button_sequence.append(button_strs[index])
    numbers[number] = " ".join(button_sequence)

number_sum_p1 = 0
for key, val in numbers.items():
    print(f"{key}: {val}")
    number_sum_p1 += key

# Part 2
numbers = set()
numbers.add(0)

new_numbers = set()
new_numbers.add(0)

modified = True

while modified:
    modified = False
    for number in new_numbers.copy():
        for func in button_funs:
            result = func(number)
            if result <= 9999:
                num_count = len(numbers)
                numbers.add(result)
                new_numbers.add(result)
                if num_count != len(numbers): modified = True
        new_numbers.remove(number)

number_sum_p2 = sum(numbers)


print("\nPart 1 sum:")
print(number_sum_p1)

print("\nPart 2 sum:")
print(number_sum_p2)

