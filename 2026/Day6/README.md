# 2026 Day 6: Obscured Airfield

Interactive explainer (ring peeling, row-by-row layout, the 8 orientations, line-by-line simulator of `2.py`):
https://claude.ai/artifact/LpdfmS4WfCZCGS6vXJqfuK

The input is a manual of wires between lights in a square grid. Each line is a light, a dash, and the lights it is wired to (`5-7,6,2`). A wire goes both ways even when only one end's line mentions it, so both parts first build `instruction_map`: every light mapped to the set of all its neighbours. A light's wire count, `len(instruction_map[light])`, is then 2 for a corner, 3 for an edge and 4 for an inside light.

- Part 1 (`1.py`): find the light in the middle. On 3×3 it is the only light with 4 wires, but on bigger grids every inside light has 4. So peel: remove every light with fewer than 4 wires (the outer ring), unhook it from its neighbours, and repeat while more than one light has 4 wires.
- Part 2 (`2.py`): lights 1, 2 and 3 have fixed target coordinates; find where light 2026 lands. Step A lays the grid out in its own frame: start at a corner, walk the edge to the next corner for row 0, then each light's one unplaced neighbour goes directly below it. Step B tries the 8 ways a square can be turned or flipped and keeps the one that puts 1, 2 and 3 on their targets.

## Why peeling finds the center

Removing a ring takes a wire from each light of the next ring in, so after recounting, that ring becomes the new outside. Each peel shrinks an n×n grid to (n−2)×(n−2):

| grid | 4-wire lights | after 1 peel | after 2 peels |
|---|---|---|---|
| 3×3 | 1 | | |
| 5×5 | 9 | 3×3, 1 | |
| 7×7 | 25 | 5×5, 9 | 3×3, 1 |
| 4×4 | 4 | 2×2, 0 | |

An even grid ends with no 4-wire light, so the loop prints `[]`: there is no single center. The real input is 41×41, which is odd, so it has exactly one.

## Why Part 2 needs three lights

Every light is placed relative to light 1: `target₁ + T(p) − T(p₁)`, where `p` is the light's `(row, col)` from step A and `T` is one of the 8 rules, applied before subtracting. Light 1 alone fixes where the grid sits but not which way it faces. Lights 1 and 3 are neighbours on one line, so the grid flipped across that line still fits both; light 2 is off that line and rules the flip out. Exactly one rule should match, and the script asserts it.

The example has its own, smaller targets (1 at `11,20`, 2 at `10,22`, 3 at `12,20`), chosen by input size: 9 lights means the example, which asks for light 7.

The answer doesn't depend on the order Python walks sets in. Each run may start from a different corner or edge and build a turned grid, and step B still finds the same position.

```sh
python3 1.py small_input.txt   # expect ['6']
python3 2.py small_input.txt   # expect light 7: 12,22
python3 1.py
python3 2.py
```
