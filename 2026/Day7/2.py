import sys
import re
from fractions import Fraction

# Part 2: X can't be found one line at a time, because some locations are only
#         pinned down by several lines together; solve every line at once as a
#         system of linear equations (one per axis) and read off X
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
target = sys.argv[2] if len(sys.argv) > 2 else "X"  # the example has no X: pass SHOVEL

with open(path) as file:
  text = file.read()

instructions = text.splitlines()
rules = {
  'at': r"(?P<name>[A-Z]+) is at (?P<x>-?\d+),(?P<y>-?\d+)",
  'from': r"(?P<name>[A-Z]+) is (?P<dx>[+-]\d+),(?P<dy>[+-]\d+) from (?P<base>[A-Z]+)",
  'between': r"(?P<name>[A-Z]+) is between (?P<a>[A-Z]+) and (?P<b>[A-Z]+)"
}

# parse: every line becomes an equation  sum(coefficient * location) = value,
# written once per axis (0 = x, 1 = y)
#   N is at x,y          ->  N             = x
#   N is dx,dy from B    ->  N - B         = dx
#   N is between A and B ->  2N - A - B    = 0
equations = []
for instruction in instructions:
  validAt = re.fullmatch(rules['at'], instruction)
  validFrom = re.fullmatch(rules['from'], instruction)
  validBetween = re.fullmatch(rules['between'], instruction)
  if validAt:
    equations.append(({validAt['name']: 1}, (int(validAt['x']), int(validAt['y']))))
  elif validFrom:
    equations.append(({validFrom['name']: 1, validFrom['base']: -1}, (int(validFrom['dx']), int(validFrom['dy']))))
  elif validBetween:
    equations.append(({validBetween['name']: 2, validBetween['a']: -1, validBetween['b']: -1}, (0, 0)))
  else:
    raise ValueError(f"unknown line: {instruction}")

def solve(axis):
  # Gauss-Jordan elimination, one equation at a time. pivots[name] is an equation
  # that starts with 1*name and contains no other pivot name.
  pivots = {}
  for coefficients, values in equations:
    row = {name: Fraction(c) for name, c in coefficients.items()}
    value = Fraction(values[axis])
    # replace every already-pivoted name in this row by its pivot equation
    for name in [n for n in row if n in pivots]:
      c = row[name]
      pivot_row, pivot_value = pivots[name]
      for n, pc in pivot_row.items():
        row[n] = row.get(n, 0) - c * pc
      value -= c * pivot_value
    row = {n: c for n, c in row.items() if c != 0}
    if not row:
      assert value == 0, "two lines contradict each other"
      continue  # this line told us nothing new
    # make the first remaining name a new pivot, and remove it from the others
    new = next(iter(row))
    c = row[new]
    row = {n: v / c for n, v in row.items()}
    value /= c
    for name, (pivot_row, pivot_value) in pivots.items():
      if new in pivot_row:
        k = pivot_row[new]
        for n, v in row.items():
          pivot_row[n] = pivot_row.get(n, 0) - k * v
        pivots[name] = ({n: v for n, v in pivot_row.items() if v != 0}, pivot_value - k * value)
    pivots[new] = (row, value)
  # the target is known only if its pivot equation has nothing else left in it
  row, value = pivots.get(target, ({}, 0))
  assert row == {target: 1}, f"{target} isn't pinned down by the instructions"
  assert value.denominator == 1, f"{target} isn't on whole coordinates"
  return int(value)

print(f"{solve(0)},{solve(1)}")
