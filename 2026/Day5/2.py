import sys
import importlib

part1 = importlib.import_module("1")   # a plain string, so the digit is fine
# Part 2: sum every distinct number reachable with any number of presses; a press that would show more than 4 digits does nothing
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  text = file.read()

buttons = text.split()

def press(number, button):
    result = part1.apply_button(number, button)      # your part 1 function
    if result > 9999:          # i.e. result has more than 4 digits
        return number                          # the press does nothing
    return result


known = set([0])                            # numbers found so far
frontier = set([0])                         # numbers found last round, not yet explored

while frontier:
    next = set()
    for number in frontier:
        for button in buttons:
            result = press(number, button)
            if result not in known:
                known.add(result)
                next.add(result)
    frontier = next                            # only explore what's new

print("Sum of known numbers:", sum(known))
print(sum(known))  # small_input.txt should give 35332647
