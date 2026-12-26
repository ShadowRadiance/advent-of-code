from collections import Counter
from collections.abc import Generator
from typing import Any

DISTANCES = {
    "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
    "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
    "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
    "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
    "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
    "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
}


def distance(current: str, instruction: str):
    return DISTANCES[current][instruction]


def consecutive_pairs(items: list[str]) -> Generator[tuple[str, str], Any]:
    for i in range(len(items) - 1):
        yield items[i], items[i + 1]


class Solver:
    def __init__(self, data: str) -> None:
        self.instructions = list(data)

    def part_a(self):
        listing = ["r"] + self.instructions

        total_distance = 0
        for a, b in consecutive_pairs(listing):
            total_distance += distance(a, b)

        return total_distance

    def part_b(self):
        self.instructions = self._reorder()
        return self.part_a()

    def _reorder(self) -> list[str]:
        # instructions needs to list all of the same letter together to get the longest lengths
        # R must be first, then each one that is furthest from the last when changing letter
        # R>V>B>G>Y>O
        counter = Counter(self.instructions)
        return list(
            "r" * counter["r"]
            + "v" * counter["v"]
            + "b" * counter["b"]
            + "g" * counter["g"]
            + "y" * counter["y"]
            + "o" * counter["o"]
        )
