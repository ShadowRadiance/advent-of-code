from solutions.day05 import Solver

EXAMPLE_INPUT = "[9] [*9] [/2] [1->9] [oct] [bksp]"

day_runner = Solver(EXAMPLE_INPUT)


def test_part_a():
    assert day_runner.part_a() == 4268


def test_part_b():
    assert day_runner.part_b() == 35332647
