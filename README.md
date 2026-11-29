# Advent of Code 2026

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

A failing test prints what your code returned (e.g. `AssertionError: 4242 != None`),
so you can run the input test, submit the answer, then paste it in place of `None`.
