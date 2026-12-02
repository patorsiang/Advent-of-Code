import sys

# Part 1: robot on a repeating roygbv strip; each letter = drive to the NEXT waypoint of that color
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  program = file.read().strip()

STRIP = "roygbv"
position = 0  # starts on r
total = 0

for letter in program:
  target = STRIP.index(letter)
  distance = (target - position) % 6
  if distance == 0:  # already on that color: full lap
    distance = 6
  total += distance
  position = target

print(total)
