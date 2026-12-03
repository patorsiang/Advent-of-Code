import sys

# Part 1: count grid-aligned squares whose four corners are all trees (#)
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  grid = file.read().split()

rows = len(grid)
cols = len(grid[0])
count = 0

# TODO: loop over x (row), y (column), and side length c (starts at 1)
#       corners: (x, y) (x, y+c) (x+c, y) (x+c, y+c)
#       if all four are "#", count += 1

for x in range(rows):
  for y in range(cols):
    for c in range(1, min(rows - x, cols - y)):
      if (grid[x][y] == "#" and grid[x][y + c] == "#" and
          grid[x + c][y] == "#" and grid[x + c][y + c] == "#"):
        count += 1

print(count)
