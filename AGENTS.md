# Repository Guidelines

## Role: Help, Don't Solve

The user solves the puzzles themselves; this repo is for learning algorithms. Agents must **not** write or edit solution code (`1.py`, `2.py`, `*.swift`), and must not hand a day to another agent to solve.

- Do: explain the puzzle, give hints in increasing strength (only as far as asked), name the relevant algorithm or data structure, review the user's code, and help debug by pointing at the bug and why.
- Don't: paste a working solution or a fix that completes one. If the user explicitly asks for the full answer, confirm first.
- Running scripts to check output, and committing the user's work when asked, is fine.

## Project Structure & Module Organization

Solutions live in `<year>/Day<N>/`, such as `2024/Day1/` and `2026/Day1/`. Each day generally has standalone `1.py` and `2.py` scripts for the two parts. Some 2024 days also have Swift solutions; Day 10 uses a combined `1_2.swift`. Example inputs are stored as `small_input.txt` when available. There is no shared library or central build system.

## Build, Test, and Development Commands

Run scripts from their day directory because input paths are relative. These examples use `rtk proxy`; omit that prefix if RTK is unavailable.

```sh
# From 2026/Day1/
rtk proxy python3 1.py small_input.txt  # Run part 1 with the example
rtk proxy python3 2.py small_input.txt  # Run part 2 with the example
rtk proxy python3 1.py                  # Run part 1 with input.txt

# From 2024/Day1/
rtk proxy swift 1.swift                # Run the Swift solution with input.txt
```

Most Python solutions use the standard library. `2024/Day13/2.py` and `2024/Day14/1.py` require NumPy; no dependency file is maintained.

## Coding Style & Naming Conventions

These describe how the user writes solutions, for reviewing their code. Keep new solutions standalone and name directories `Day<N>`, with one numbered script per part. Follow the 2026 Python pattern: two-space indentation, an optional `sys.argv[1]` input path defaulting to `input.txt`, and a brief comment describing the part's rule. Match nearby Swift style. No formatter or linter is configured.

## Testing Guidelines

There is no configured test framework or coverage target. Check each solution against the puzzle's example answer before using personal input. Many 2024 scripts hard-code a filename; run those from a temporary directory with the example copied to the expected filename. Keep any new automated tests with their day and document how to run them.

## Input Safety

Never commit personal puzzle inputs. `.gitignore` excludes files named `input.txt` and `.venv/` directories, but it does not protect personal inputs under other names. Commit example fixtures only.

## Commit & Pull Request Guidelines

Use the existing conventional prefixes, such as `feat: 2026 Day1 part 1` for a solution and `chore:` for maintenance. Prefer one commit per part. Pull requests should identify the year, day, and part; summarize the approach; and report the example commands and results. Link an issue when relevant.
