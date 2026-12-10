import sys
from math import isqrt

# Part 2: TODO describe the rule
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
OFFSET = 100000000000000  # added to "Password start" in part 2

with open(path) as file:
  text = file.read()

lines = text.splitlines()
seed = lines[0].split(":", 1)[1].strip()
start = int(lines[1].split(":", 1)[1]) - 1 + OFFSET
length = int(lines[2].split(":", 1)[1])
pwd_length = start+length

def length_after(k):
  return len(seed) + k * (k + 1) // 2

def step_of(p):
  return (isqrt(1 + 8 * (p - len(seed))) + 1) // 2

def letter_at(p):
  while p >= len(seed):
    k = step_of(p)
    p = 2 * (k - 1) - (p - length_after(k - 1))
  return seed[p]

print(''.join(letter_at(p) for p in range(start, pwd_length)))
