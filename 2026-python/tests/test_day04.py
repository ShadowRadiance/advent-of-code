import pytest
from solutions.day04 import part_a, part_b

EXAMPLE_INPUT = """\
""".strip("
")


def test_part_a():
    assert part_a(EXAMPLE_INPUT) == None


@pytest.mark.skip(reason="Part B not started yet")
def test_part_b():
    assert part_b(EXAMPLE_INPUT) == None
