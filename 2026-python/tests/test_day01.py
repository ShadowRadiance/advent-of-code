from solutions.day01 import Solver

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
""".strip("\n")


def test_part_a():
    assert Solver(EXAMPLE_INPUT).part_a() == 186276


def test_part_b():
    assert Solver(EXAMPLE_INPUT).part_b() == 193050
