from collections import Counter
from functools import reduce


def parse(data: str):
    return data.splitlines()


def counter(data: str):
    parsed = parse(data)
    return Counter(parsed)


def total(top_3):
    top_3_keys = (x[0] for x in top_3)
    top_3_ints = map(int, top_3_keys)
    return reduce(lambda a, b: a * b, top_3_ints)


def part_a(data: str):
    counts = counter(data)
    top_3 = counts.most_common(3)
    return total(top_3)


def part_b(data: str):
    counts = counter(data)
    items = counts.items()
    sorted_items = sorted(items, key=lambda x: x[1])
    top_3 = sorted_items[0:3]
    return total(top_3)
