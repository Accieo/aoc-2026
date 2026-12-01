import unittest
from collections import Counter
from math import prod
from pathlib import Path

DAY = Path(__file__).stem  # "day01"
ROOT = Path(__file__).parent.parent


def read(kind: str) -> str:
    return (ROOT / f"files/{kind}/{DAY}.txt").read_text()


def part1(data: str):
    most_common = Counter(data.splitlines()).most_common(3)
    return prod([int(k) for k, _ in most_common])


def part2(data: str):
    counter = Counter(data.splitlines()).most_common()[-3:]
    return prod([int(k) for k, _ in counter])


class Test(unittest.TestCase):
    def test_example_part1(self):
        self.assertEqual(part1(read("example")), 186276)

    def test_example_part2(self):
        self.assertEqual(part2(read("example")), 193050)

    def test_input_part1(self):
        self.assertEqual(part1(read("input")), 108962172)

    def test_input_part2(self):
        self.assertEqual(part2(read("input")), 7919340)


if __name__ == "__main__":
    data = read("input")
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
