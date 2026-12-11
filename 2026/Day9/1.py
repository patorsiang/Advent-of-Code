import sys

# Part 1: Score tiles with exactly one possible shape.
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  text = file.read()

grid = text.splitlines()

shapes = {
  '|': ((-1, 0), (1, 0)),
  '-': ((0, -1), (0, 1)),
  'F': ((1, 0), (0, 1)),
  '7': ((1, 0), (0, -1)),
  'L': ((-1, 0), (0, 1)),
  'J': ((-1, 0), (0, -1)),
}

base_time = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

candidates = {
  (row, column): set(shapes) if tile == '.' else {tile}
  for row, line in enumerate(grid)
  for column, tile in enumerate(line)
  if tile != '#'
}

changed = True
while changed:
  changed = False
  for (row, column), options in candidates.items():
    invalid = set()
    for shape in options:
      for dr, dc in shapes[shape]:
        neighbour = candidates.get((row + dr, column + dc), set())
        if not any((-dr, -dc) in shapes[other] for other in neighbour):
          invalid.add(shape)
          break
      for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        if (dr, dc) in shapes[shape]:
          continue
        neighbour = candidates.get((row + dr, column + dc), set())
        if neighbour and all((-dr, -dc) in shapes[other] for other in neighbour):
          invalid.add(shape)
    if invalid:
      options.difference_update(invalid)
      changed = True

print(sum(
  base_time[next(iter(options))] * (1 + row + 1000 * column)
  for (row, column), options in candidates.items()
  if len(options) == 1
))
