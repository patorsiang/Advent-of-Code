import sys
from collections import defaultdict

# Part 1: TODO describe the rule
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  text = file.read()

instructions = text.splitlines()

"""
  To find a center from the instructions which having a patter like  this:
  number - [number] E.g. A - B, C, D meaning A link to B, C, D
  7-8
  6-9,8
  1-4,6
  5-7,6,2
  9-2,4
  3-1
  8-3
  draw like
  4--9--2
  |  |  |
  1--6--5
  |  |  |
  3--8--7

  the middle is 6#
"""
# every wire goes both ways: "6-9" means 9 is also linked to 6
instruction_map = defaultdict(set)

for instruction in instructions:
  main, subs = instruction.split('-')
  for sub in subs.split(','):
    instruction_map[main].add(sub)
    instruction_map[sub].add(main)

def get_key_by_value(links=4):
  return [k for k, v in instruction_map.items() if len(v) == links]

def drop_corner_n_edge():
  # the outer ring is every light with fewer than 4 wires
  corner_n_edge = [k for k, v in instruction_map.items() if len(v) < 4]
  for key in corner_n_edge:
    for link in instruction_map.pop(key):
      if link in instruction_map:
        instruction_map[link].discard(key)


if __name__ == "__main__":
  center = get_key_by_value()

  while len(center) > 1:
    drop_corner_n_edge()
    center = get_key_by_value()

  print(center)
