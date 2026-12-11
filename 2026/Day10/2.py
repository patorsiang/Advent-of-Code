import sys
import heapq
from collections import deque

# Part 2: TODO describe the rule
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  regions = file.read().strip().split("\n\n")

MOVES = ((-1, 0), (1, 0), (0, -1), (0, 1))  # up, down, left, right

def bfs(grid, start):
  distances = {start: 0}
  queue = deque([start])
  while queue:
    row, col = queue.popleft()
    for dr, dc in MOVES:
      next_row, next_col = row + dr, col + dc
      next_pos = (next_row, next_col)
      if (0 <= next_row < len(grid) and 0 <= next_col < len(grid[next_row])
          and grid[next_row][next_col] != '#' and next_pos not in distances):
        distances[next_pos] = distances[(row, col)] + 1
        queue.append(next_pos)
  return distances

def press(grid, state, dr, dc):
  result = []
  for row, col in state:
    next_row, next_col = row + dr, col + dc
    if (0 <= next_row < len(grid) and 0 <= next_col < len(grid[next_row])
        and grid[next_row][next_col] != '#'):
      result.append((next_row, next_col))
    else:
      result.append((row, col))
  return tuple(result)

def fewest_presses(grid):
  start = tuple((row, col) for row, line in enumerate(grid)
                for col, cell in enumerate(line) if cell == '@')
  def done(state):
    return all(grid[row][col] == 'S' for row, col in state)
  distances = {}
  for row, line in enumerate(grid):
    for col, cell in enumerate(line):
      if cell == 'S':
        for pos, distance in bfs(grid, (row, col)).items():
          distances[pos] = min(distances.get(pos, float('inf')), distance)

  def guess(state):
    return max((distances.get(pos, float('inf')) for pos in state), default=0)
  queue = [(guess(start), 0, start)]
  best = {start: 0}
  while queue:
    _, steps, state = heapq.heappop(queue)
    if steps != best[state]:
      continue
    if done(state):
      return steps
    for dr, dc in MOVES:
      next_state = press(grid, state, dr, dc)
      next_steps = steps + 1
      if next_steps < best.get(next_state, float('inf')):
        best[next_state] = next_steps
        heapq.heappush(queue, (next_steps + guess(next_state), next_steps, next_state))
  return None

answer = 1
for region in regions:
  answer *= fewest_presses(region.splitlines())
print(answer)
