import sys
from collections import Counter

# Part 2: rearrange the program; each step use the remaining color that moves the robot furthest
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  program = file.read().strip()

STRIP = "roygbv"
counts = Counter(program)
position = 0  # starts on r
total = 0

for letter in program:
  for back in range(6):
    color_index = (position - back) % 6
    color = STRIP[color_index]
    if counts[color] > 0:
      distance = 6 - back
      break
  counts[color] -= 1
  total += distance
  position = color_index

print(total)
