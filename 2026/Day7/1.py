import sys
import re

# Part 1: TODO describe the rule
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  text = file.read()

points = {}
instructions = text.splitlines()
rules = {
  'at': r"(?P<name>[A-Z]+) is at (?P<x>-?\d+),(?P<y>-?\d+)",
  'from': r"(?P<name>[A-Z]+) is (?P<dx>[+-]\d+),(?P<dy>[+-]\d+) from (?P<base>[A-Z]+)",
  'between': r"(?P<name>[A-Z]+) is between (?P<a>[A-Z]+) and (?P<b>[A-Z]+)"
}

for instruction in instructions:
  validAt = re.fullmatch(rules['at'], instruction)
  validFrom = re.fullmatch(rules['from'], instruction)
  validBetween = re.fullmatch(rules['between'], instruction)
  if bool(validAt):
    points[validAt['name']] = int(validAt['x']), int(validAt['y'])
  elif bool(validFrom):
    points[validFrom['name']] = { 'base': validFrom['base'], 'd': (int(validFrom['dx']), int(validFrom['dy'])) }
  elif bool(validBetween):
    points[validBetween['name']] = { 'a': validBetween['a'], 'b': validBetween['b'] }

def add (a, b):
  return tuple(a + b for a, b in zip(a, b))

if __name__ == '__main__':
  while not isinstance(points['SHOVEL'], tuple):
    for k, v in points.items():
      if type(v) is not tuple:
        if 'base' in v:
          base = points.get(v['base'])
          if isinstance(base, tuple):
            points[k] = add(base, v['d'])
        else:
          a = points.get(v['a'])
          b = points.get(v['b'])
          if isinstance(a, tuple) and isinstance(b, tuple):
            points[k] = tuple(x / 2 for x in add(a, b))
  print(points['SHOVEL'])
