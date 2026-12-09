import os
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

print(lines)
seed = lines[0].split()[-1]

pass_start = lines[1].split()[-1]
pass_start = int(pass_start)

pass_len = lines[2].split()[-1]
pass_len = int(pass_len)


n = 1
password = seed

while len(password) < pass_start + pass_len:
    sub = password[n-1:n*2-1]
    n += 1
    password += sub[::-1]

password = password[pass_start-1:pass_start+pass_len-1]

print("Part 1 password:")
print(password)
print()

n = 1
password = seed

pass_start += 100000000000000

termwidth = 80
try:
    termwidth = os.get_terminal_size().columns
except OSError: pass

while len(password) < pass_start + pass_len:
    sub = password[n-1:n*2-1]
    n += 1
    password += sub[::-1]
    if len(sub) <= termwidth:
        print(sub[::-1])
    else: break

password = password[pass_start-1:pass_start+pass_len-1]

print("Part 2 password:")
print(password)
