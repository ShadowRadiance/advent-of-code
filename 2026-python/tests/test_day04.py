from textwrap import dedent

from solutions.day04 import Solver

EXAMPLE_INPUT = dedent(
    """\
    rgbrgbrgbr
    ?rv
    o??v???y
    ??bg?v??
    ??b?????
    ???
    """
).strip("\n")


def test_part_a_1():
    assert Solver("rgbrgbrgbr").part_a() == 3


def test_part_a_2():
    assert Solver("?rv").part_a() == 2


def test_part_a_3():
    assert Solver("o??v???y").part_a() == 5


def test_part_a_4():
    assert Solver("??bg?v??").part_a() == 4


def test_part_a_5():
    assert Solver("??b?????").part_a() == 1


def test_part_a_6():
    assert Solver("???").part_a() == 1


def test_part_a():
    assert Solver(EXAMPLE_INPUT).part_a() == 16


EXAMPLE_INPUT_B = dedent(
    """\
    rro??
    ?g
    ?g???
    ??r?????
    ??g?
    ??
    yy?v?o
    ???v
    b?g??
    ?y??v?or
    ????r?o
    ??
    ?????
    ?r??v?r
    """.strip()
)


def test_part_b():
    assert Solver(EXAMPLE_INPUT_B).part_b() == 16
