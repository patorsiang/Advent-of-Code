import sys
import importlib

# Part 2: the whole file is one barcode split by stray newlines; find its fewest instructions
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  text = file.read()

barcode = "".join([line.strip() for line in text.splitlines() if line.strip()])

part1 = importlib.import_module("1")

best = part1.fewest_instructions(barcode)
print(len(barcode), best)  # small_input2.txt should give 70 16
