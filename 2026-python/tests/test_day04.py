from textwrap import dedent

import pytest

from solutions.day04 import part_a, part_b

EXAMPLE_INPUT = dedent(
    """\
    rgbrgbrgbr
    ?rv
    o??v???y
    ??bg?v??
    ??b?????
    ???
    """
).strip()


def test_part_a_1():
    assert part_a("rgbrgbrgbr") == 3


def test_part_a_2():
    assert part_a("?rv") == 2


def test_part_a_3():
    assert part_a("o??v???y") == 5


def test_part_a_4():
    assert part_a("??bg?v??") == 4


def test_part_a_5():
    assert part_a("??b?????") == 1


def test_part_a_6():
    assert part_a("???") == 1


def test_part_a():
    assert part_a(EXAMPLE_INPUT) == 16


@pytest.mark.skip(reason="Part B not started yet")
def test_part_b():
    assert part_b("") == None
