# 2026 Day 3: Foggy Forest

Count grid-aligned squares whose four corners are all trees (`#`).

Examples (`small_input_N.txt`) and their expected counts:

| N | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|----|
| squares | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 2 | 5 | 30 |

```sh
for n in $(seq 10); do python3 1.py small_input_$n.txt; done   # expect 1 1 1 1 2 2 2 2 5 30
python3 1.py
```

## Part 2: rotated squares count too

Examples (`small_input2_N.txt`) and their expected counts:

| N | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| squares | 1 | 1 | 1 | 1 | 6 | 6 | 5 | 196 |

```sh
for n in $(seq 8); do python3 2.py small_input2_$n.txt; done   # expect 1 1 1 1 6 6 5 196
python3 2.py
```
