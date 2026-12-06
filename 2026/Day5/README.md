# 2026 Day 5: Rhythmic Factory

Interactive explainer (microwave, Part 1 press tree, Part 2 graph, step-by-step loop simulator):
https://claude.ai/artifact/Sn1y4q9hW9rEuCqosHDk1W

The input is the set of buttons on the microwave, not a sequence to press in order. On every press you may pick any button, as often as you like. The screen starts at 0. Sum every distinct number the screen can show.

- Part 1 (`1.py`): at most 3 presses. Three nested loops, one per press, each over every button; a `set` keeps each number once.
- Part 2 (`2.py`): any number of presses, but a press that would show more than 4 digits does nothing. Breadth-first search: `known` holds every number found, and `frontier` holds the numbers found last round that haven't had their buttons tried yet. Each round presses every button on every frontier number, and the results not already in `known` become the next frontier.

## Why Part 2's loop repeats, and why it stops

One round reaches exactly one press further, so 999 (`[9][9][9]`) can't appear before round 3. With no press limit you can't know how many rounds the hardest number needs, so the loop runs `while frontier:` and goes as deep as it takes, until a round finds nothing new.

For the example buttons:

| round | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| new numbers | 1 | 4 | 16 | 56 | 171 | 464 | 1031 | 1743 | 1985 | 1397 | 734 | 307 | 104 | 23 | 3 | 0 |

The last ones found, 6304, 7096 and 7522, each need 15 presses. Altogether 8,040 of the 10,000 possible numbers are reachable. The rest, such as 1596, can never be made with these buttons.

It can't run forever: a number goes into `known` only once and at most 10,000 exist, so the frontier must eventually come out empty. Stopping then is safe, because every button on every known number already lands on a known number.

```sh
python3 1.py small_input.txt   # expect 4268
python3 2.py small_input.txt   # expect 35332647
python3 1.py
python3 2.py
```
