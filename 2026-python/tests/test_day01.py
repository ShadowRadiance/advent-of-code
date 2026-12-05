import pytest
from solutions.day01 import part_a, part_b

EXAMPLE_INPUT = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
""".strip()


def test_part_a():
    assert part_a(EXAMPLE_INPUT) == 186276


def test_part_b():
    assert part_b(EXAMPLE_INPUT) == 193050
