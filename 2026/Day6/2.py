import sys
from collections import defaultdict

# Part 2: lay the lights out as a grid, then rotate/flip it so lights 1, 2 and 3
#         land on their target coordinates; give the coordinates of light 2026
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  text = file.read()

instructions = text.splitlines()

# every wire goes both ways: "6-9" means 9 is also linked to 6
instruction_map = defaultdict(set)

for instruction in instructions:
  main, subs = instruction.split('-')
  for sub in subs.split(','):
    instruction_map[main].add(sub)
    instruction_map[sub].add(main)

# the 3x3 example has its own, smaller targets; its answer for light 7 is 12,22
if len(instruction_map) == 9:
  targets = {'1': (11, 20), '2': (10, 22), '3': (12, 20)}
  ask = '7'
else:
  targets = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
  ask = '2026'

def wires(light):
  return len(instruction_map[light])

# step A, piece 2: start at a corner and walk the edge to the next corner = row 0
corner = next(light for light in instruction_map if wires(light) == 2)
row = [corner]
while True:
  last = row[-1]
  candidates = [n for n in instruction_map[last] if wires(n) < 4 and n not in row]
  row.append(candidates[0])  # from the first corner either edge works; it only flips the grid
  if wires(row[-1]) == 2:
    break

# piece 3: each light's one unplaced neighbour goes directly below it
grid = [row]
placed = set(row)
while len(placed) < len(instruction_map):
  new_row = []
  for light in grid[-1]:
    below = instruction_map[light] - placed
    assert len(below) == 1, light
    new_row += below
  placed.update(new_row)
  grid.append(new_row)

# piece 4: light -> (row, col)
pos = {}
for r, lights in enumerate(grid):
  for c, light in enumerate(lights):
    pos[light] = (r, c)

# step B: the 8 ways a square grid can be turned or flipped
rules = [
  lambda r, c: (r, c),
  lambda r, c: (c, r),
  lambda r, c: (-r, c),
  lambda r, c: (r, -c),
  lambda r, c: (-r, -c),
  lambda r, c: (-c, r),
  lambda r, c: (c, -r),
  lambda r, c: (-c, -r),
]

def place(rule, light):
  # light 1's target, plus this light's offset from light 1 after turning
  a, b = rule(*pos[light])
  a1, b1 = rule(*pos['1'])
  x1, y1 = targets['1']
  return (x1 + a - a1, y1 + b - b1)

matches = [rule for rule in rules if all(place(rule, light) == targets[light] for light in ('2', '3'))]
assert len(matches) == 1, f"{len(matches)} orientations match"

x, y = place(matches[0], ask)
print(f"light {ask}: {x},{y}")
