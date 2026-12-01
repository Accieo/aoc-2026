# Advent of Code 2026

| Day | Solution | Part 1 | Part 2 |
|:---:|:---------|:------:|:------:|
| 1  | [day01.py](https://github.com/Accieo/aoc-2026/blob/main/days/day01.py) | ⭐ | ⭐ |
| 2  | [day02.py](https://github.com/Accieo/aoc-2026/blob/main/days/day02.py) | ☆ | ☆ |
| 3  | [day03.py](https://github.com/Accieo/aoc-2026/blob/main/days/day03.py) | ☆ | ☆ |
| 4  | [day04.py](https://github.com/Accieo/aoc-2026/blob/main/days/day04.py) | ☆ | ☆ |
| 5  | [day05.py](https://github.com/Accieo/aoc-2026/blob/main/days/day05.py) | ☆ | ☆ |
| 6  | [day06.py](https://github.com/Accieo/aoc-2026/blob/main/days/day06.py) | ☆ | ☆ |
| 7  | [day07.py](https://github.com/Accieo/aoc-2026/blob/main/days/day07.py) | ☆ | ☆ |
| 8  | [day08.py](https://github.com/Accieo/aoc-2026/blob/main/days/day08.py) | ☆ | ☆ |
| 9  | [day09.py](https://github.com/Accieo/aoc-2026/blob/main/days/day09.py) | ☆ | ☆ |
| 10 | [day10.py](https://github.com/Accieo/aoc-2026/blob/main/days/day10.py) | ☆ | ☆ |
| 11 | [day11.py](https://github.com/Accieo/aoc-2026/blob/main/days/day11.py) | ☆ | ☆ |
| 12 | [day12.py](https://github.com/Accieo/aoc-2026/blob/main/days/day12.py) | ☆ | ☆ |

⭐ = solved · ☆ = not yet

## Setup

Put your session cookie (browser devtools → Cookies → `session`) in `cookie.txt`.

```sh
./new-day.sh 1
```

Paste the example from the puzzle into `files/example/day01.txt`.

## Run

```sh
uv run days/day01.py
```

## Test

Each day has `test_example_*` and `test_input_*` tests; pick with `-k`.

```sh
uv run -m unittest days/day01.py                   # day 1, example + input
uv run -m unittest days/day01.py -k example        # day 1, example only
uv run -m unittest days/day01.py -k input          # day 1, input only
uv run -m unittest days/day01.py -k example_part1  # one test

uv run -m unittest discover -s days -p "day*.py"              # all days
uv run -m unittest discover -s days -p "day*.py" -k example   # all days, example only
uv run -m unittest discover -s days -p "day*.py" -k input     # all days, input only

uv run -m unittest discover -s days -p "day*.py" -v           # -v lists every test
```
