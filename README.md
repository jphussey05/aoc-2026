# Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026), written in Python.

## The rule

Every line of solution code in this repo is typed by me. No AI writes it or autocompletes it.

Think of it like a crossword in pen: a puzzle a day, solved the slow way, because the slow way is the fun part.

The docs and repo housekeeping (like this README) don't count toward the rule. The puzzles do.

## About Advent of Code

[Advent of Code](https://adventofcode.com/) is an annual set of programming puzzles that unlock one per day from December 1 through 12. [Eric Wastl](https://was.tl/) builds and runs it. Each puzzle has 2 parts, and the second part usually twists the first in a way that punishes shortcuts. If you like the event, consider [supporting it](https://adventofcode.com/2026/support).

## Running the solutions

You'll need Python 3. Each day is one script, `dayNN.py`, that prints the answers to both parts. [`utils.py`](utils.py) holds the shared input reader, which loads files from a `data/` folder.

Each script runs against the puzzle's example input, `data/dayNN_sample.txt`, by default, so I can check my logic against the answer the puzzle gives. Passing `sample=False` to `get_contents` switches to the real input, `data/dayNN.txt`.

Advent of Code [asks people not to share their inputs](https://adventofcode.com/2026/about), so `data/` is gitignored. To run a day yourself, log in, save your input and the puzzle's example into `data/`, and run the script from the repo root:

```
python day01.py
```

## Progress

| Day | Part 1 | Part 2 | Notes |
|-----|:------:|:------:|-------|
| [1](day01.py) | ⭐ | ⭐ | Easier than most Day 1s, if I remember right. Things scale fast, so I'll take the easy start. |
