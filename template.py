import unittest
from pathlib import Path

DAY = Path(__file__).stem  # "day01"
ROOT = Path(__file__).parent.parent


def read(kind: str) -> str:
    return (ROOT / f"files/{kind}/{DAY}.txt").read_text()


def part1(data: str):
    lines = data.splitlines()
    return 0


def part2(data: str):
    lines = data.splitlines()
    return 0


class Test(unittest.TestCase):
    def test_example_part1(self):
        self.assertEqual(part1(read("example")), None)

    def test_example_part2(self):
        self.assertEqual(part2(read("example")), None)

    def test_input_part1(self):
        self.assertEqual(part1(read("input")), None)

    def test_input_part2(self):
        self.assertEqual(part2(read("input")), None)


if __name__ == "__main__":
    data = read("input")
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
