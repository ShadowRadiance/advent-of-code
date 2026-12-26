from solutions.day06 import Solver

EXAMPLE_INPUT = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip("\n")


def test_part_a():
    assert Solver(EXAMPLE_INPUT).part_a() == "6"


def test_part_b():
    assert Solver(EXAMPLE_INPUT).part_b() == "None"
