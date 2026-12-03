import sys

# Part 2: count squares at ANY rotation whose four corners are all trees (#)
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  grid = file.read().split()

rows = len(grid)
cols = len(grid[0])
count = 0

"""
A square is set by a start corner A and a step (dr, dc) = the first side.
Turning a step 90°: (dr, dc) → (dc, -dr).

A = (x, y)
B = (x+dr,    y+dc)       # take the step
C = (x+dr+dc, y+dc-dr)    # turn 90°, take it again
D = (x+dc,    y-dr)       # = A + turned step

Every square can be walked from each of its 4 corners, so it has 4 steps,
each the previous one turned 90°. Keep only dr ≥ 1, dc ≥ 0: exactly one of
the four lands there, so each square is counted once.

- dc = 0 → step (dr, 0) → a non-rotated square (side dr)
- dc > 0 → a rotated square
"""

for x in range(rows):
  for y in range(cols):
    if grid[x][y] != "#":
      continue

    # step (dr, dc) = first side of square
    for dr in range(1, rows):
      for dc in range(0, cols):
        # corners of square
        A = (x, y)
        B = (x + dr, y + dc)
        C = (x + dr + dc, y + dc - dr)
        D = (x + dc, y - dr)

        # check if all corners are trees (#)
        if (0 <= B[0] < rows and 0 <= B[1] < cols and grid[B[0]][B[1]] == "#" and
            0 <= C[0] < rows and 0 <= C[1] < cols and grid[C[0]][C[1]] == "#" and
            0 <= D[0] < rows and 0 <= D[1] < cols and grid[D[0]][D[1]] == "#"):
          count += 1

print(count)
