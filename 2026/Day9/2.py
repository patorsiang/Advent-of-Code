import sys

# Part 2: Every tile must join one closed loop; guess where the rules get stuck.
sys.setrecursionlimit(10000)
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

def propagate(candidates, todo):
  # Part 1's two rules, but only re-checking tiles next to one that changed.
  while todo:
    row, column = todo.pop()
    options = candidates[(row, column)]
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
      if not options:
        return False  # no shape fits this tile: the last guess was wrong
      for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        if (row + dr, column + dc) in candidates:
          todo.add((row + dr, column + dc))
  return True

def has_small_loop(candidates):
  # Follow decided wires; a loop that closes before covering every tile is wrong.
  seen = set()
  for start, options in candidates.items():
    if start in seen or len(options) != 1:
      continue
    seen.add(start)
    group = [start]
    closed = True
    for row, column in group:
      shape = next(iter(candidates[(row, column)]))
      for dr, dc in shapes[shape]:
        nxt = (row + dr, column + dc)
        if len(candidates[nxt]) != 1:
          closed = False  # still open at this end, so it can grow
        elif nxt not in seen:
          seen.add(nxt)
          group.append(nxt)
    if closed and len(group) < len(candidates):
      return True
  return False

def solve(candidates):
  if has_small_loop(candidates):
    return None
  undecided = [tile for tile, options in candidates.items() if len(options) > 1]
  if not undecided:
    return candidates
  tile = min(undecided, key=lambda tile: len(candidates[tile]))
  for shape in sorted(candidates[tile]):
    guess = {key: set(options) for key, options in candidates.items()}
    guess[tile] = {shape}
    row, column = tile
    around = {(row + dr, column + dc) for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1))}
    if propagate(guess, around & guess.keys()):  # the guess changes its neighbours
      result = solve(guess)
      if result:
        return result
  return None

assert propagate(candidates, set(candidates))
board = solve(candidates)

print(sum(
  base_time[next(iter(options))] * (1 + row + 1000 * column)
  for (row, column), options in board.items()
))
