# 2026 Day 2: Fulminating Farmland

Interactive explainer (robot ring, Part 1 vs Part 2, step-by-step code trace):
https://claude.ai/artifact/9WuKCNY4TwRshKCsnQFG4F

- Part 1 (`1.py`): simulation. Follow the program in file order; distance = `(target - position) % 6`, 0 becomes 6.
- Part 2 (`2.py`): greedy simulation. Count the letters (`Counter`), and each step take the remaining color that drives furthest.

```sh
python3 1.py small_input.txt   # expect 16
python3 1.py
python3 2.py
```
