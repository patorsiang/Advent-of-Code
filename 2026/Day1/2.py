import sys
from collections import Counter

# python3 2.py small_input.txt  -> check against the example answer first
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  lines = file.read().splitlines()
  counter = Counter(map(int, lines))

result = 1

# multiply the number having the 3 lowest counts
for number, count in counter.most_common()[:-4:-1]:
  result *= number

print(result)
