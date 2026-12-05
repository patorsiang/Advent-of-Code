import sys

# Part 2: the whole file is one barcode split by stray newlines; find its fewest instructions
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  text = file.read()

barcode = "".join([line.strip() for line in text.splitlines() if line.strip()])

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
            return L

best = fewest_instructions(barcode)
print(len(barcode), best)  # small_input2.txt should give 70 16
