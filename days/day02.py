import unittest
from collections import Counter
from pathlib import Path

DAY = Path(__file__).stem
ROOT = Path(__file__).parent.parent

WAYPOINTS = "roygbv"


def read(kind: str, suffix: str = "") -> str:
    return (ROOT / f"files/{kind}/{DAY}{suffix}.txt").read_text().strip()


def steps_to_target(buffer: list[str], start: str, target: str) -> int:
    if start == target:
        return len(buffer)

    n = len(buffer)
    start_idx = buffer.index(start)
    target_idx = buffer.index(target)

    return (target_idx - start_idx) % n


def sort_by_distance(buffer: list[str]) -> list[str]:
    cycle = list(WAYPOINTS)
    counts = Counter(buffer)
    current = cycle[0]
    stack = []
    while counts:
        best = max(counts, key=lambda c: steps_to_target(cycle, current, c))
        stack.append(best)
        counts[best] -= 1
        if counts[best] == 0:
            del counts[best]
        current = best
    return stack


def part1(data: str):
    waypoints = list(WAYPOINTS)
    total_steps = 0
    current = waypoints[0]
    for target in data:
        total_steps += steps_to_target(buffer=waypoints, start=current, target=target)
        current = target
    return total_steps


def part2(data: str):
    waypoints = sort_by_distance(buffer=list(data))
    total_steps = 0
    current = waypoints[0]
    for target in waypoints:
        total_steps += steps_to_target(
            buffer=list(WAYPOINTS), start=current, target=target
        )
        current = target
    return total_steps


class Test(unittest.TestCase):
    def test_example_part1(self):
        for suffix, expected in [("a", 16), ("b", 11), ("c", 30), ("d", 35)]:
            with self.subTest(example=suffix):
                self.assertEqual(part1(read("example", suffix)), expected)

    def test_example_part2(self):
        for suffix, expected in [("e", 32), ("f", 33), ("g", 55), ("h", 103)]:
            with self.subTest(example=suffix):
                self.assertEqual(part2(read("example", suffix)), expected)

    def test_input_part1(self):
        self.assertEqual(part1(read("input")), 3645)

    def test_input_part2(self):
        self.assertEqual(part2(read("input")), 5887)


if __name__ == "__main__":
    data = read("input")
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
