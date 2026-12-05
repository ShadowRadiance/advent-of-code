from collections import Counter
from functools import reduce
from math import prod
from operator import itemgetter  # for tuple extraction

prefer_idiomatic = True


def parse(data: str):
    return data.splitlines()


def counter(data: str):
    parsed = parse(data)
    return Counter(parsed)


def total_v1(top_3):
    top_3_keys = (x[0] for x in top_3)
    top_3_ints = map(int, top_3_keys)
    return reduce(lambda a, b: a * b, top_3_ints)


def total_v2(top_3):
    # Idiomatic by line of v1
    top_3_keys = (key for key, _ in top_3)
    top_3_ints = (int(x) for x in top_3_keys)
    return prod(top_3_ints)


def total(top_3):
    return prod(int(key) for key, _ in top_3)


def part_a(data: str):
    counts = counter(data)
    top_3 = counts.most_common(3)
    return total(top_3)


def least_common_v1(n: int, counts: Counter):
    items = counts.items()
    sorted_items = sorted(items, key=lambda x: x[1])
    return sorted_items[0:n]


def least_common_v2(n: int, counts: Counter):
    # Idiomatic by line of v1
    items = counts.items()
    sorted_items = sorted(items, key=itemgetter(1))
    return sorted_items[:n]


def least_common(n: int, counts: Counter):
    return counts.most_common()[-n:]


def part_b(data: str):
    counts = counter(data)
    bottom_3 = least_common(3, counts)
    return total(bottom_3)
