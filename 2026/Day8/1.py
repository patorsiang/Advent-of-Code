import sys

# Part 1: TODO describe the rule
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  text = file.read()

lines = text.splitlines()
seed = lines[0].split(":", 1)[1].strip()
start = int(lines[1].split(":", 1)[1]) - 1
length = int(lines[2].split(":", 1)[1])
pwd_length = start+length

N = 0
while len(seed) < pwd_length:
  seed += "".join(reversed(seed[N:2*N+1]))
  N += 1

print(seed[start:pwd_length])
