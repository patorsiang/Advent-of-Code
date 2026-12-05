import sys

# Part 1: sum, over all barcodes, the fewest instructions whose repetition matches every known colour (? = any)
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  barcodes = file.read().split()

total = 0

def fits(barcode, L):
    slots = ['?'] * L
    for k in range(len(barcode)):
        c = barcode[k]
        if c == '?':
            continue
        s = k % L
        if slots[s] == '?':
            slots[s] = c
        elif slots[s] != c:
            return False          # one slot would need two colours
    return True                   # got through with no clash

def fewest_instructions(barcode):
    for L in range(1, len(barcode) + 1):
        if fits(barcode, L):
            return L              # first L that works is the shortest            # first L that works is the shortest


for barcode in barcodes:
  best = fewest_instructions(barcode)
  print(barcode, best)
  total += best

print(total)  # small_input.txt should give 16
