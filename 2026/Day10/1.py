import sys
from collections import deque

# Part 1: TODO describe the rule
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  regions = file.read().strip().split("\n\n")

def bfs(grid, start):
  distances = {start: 0}
  queue = deque([start])
  while queue:
    row, col = queue.popleft()
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
      next_row, next_col = row + dr, col + dc
      next_pos = (next_row, next_col)
      if (0 <= next_row < len(grid) and 0 <= next_col < len(grid[next_row])
          and grid[next_row][next_col] != '#' and next_pos not in distances):
        distances[next_pos] = distances[(row, col)] + 1
        queue.append(next_pos)
  return distances

def fewest_moves(grid):
  positions = [(row, col, cell)
               for row, line in enumerate(grid)
               for col, cell in enumerate(line)
               if cell in ('@', 'S')]
  robots = [(row, col) for row, col, cell in positions if cell == '@']
  shelters = [(row, col) for row, col, cell in positions if cell == 'S']

  robot_to_shelter = [
    [bfs(grid, robot).get(shelter, float('inf')) for shelter in shelters]
    for robot in robots
  ]
  costs = {0: 0}
  for distances in robot_to_shelter:
    next_costs = {}
    for used, cost in costs.items():
      available = ((shelter, distance)
                   for shelter, distance in enumerate(distances)
                   if not used & (1 << shelter))
      for shelter, distance in available:
        mask = used | (1 << shelter)
        next_costs[mask] = min(next_costs.get(mask, float('inf')), cost + distance)
    costs = next_costs
  return min(costs.values(), default=float('inf'))

answer = 1
for region in regions:
  answer *= fewest_moves(region.splitlines())
print(answer)
