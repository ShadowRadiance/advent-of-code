from collections import Counter
from math import prod


class Solver:
    def __init__(self, data: str):
        self.counter = Counter(data.splitlines())

    def part_a(self):
        top_3 = self.counter.most_common(3)
        return self._total(top_3)

    def part_b(self):
        bottom_3 = self._least_common(3)
        return self._total(bottom_3)

    def _least_common(self, n: int):
        return self.counter.most_common()[-n:]

    def _total(self, top_3: list[tuple[str, int]]):
        return prod(int(key) for key, _ in top_3)
