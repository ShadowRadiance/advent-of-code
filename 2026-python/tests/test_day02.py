from solutions.day02 import Solver


def test_part_a_1():
    assert Solver("obbvb").part_a() == 16


def test_part_a_2():
    assert Solver("roygbv").part_a() == 11


def test_part_a_3():
    assert Solver("vbgyor").part_a() == 30


def test_part_a_4():
    assert Solver("vvvvvv").part_a() == 35


def test_part_b_1():
    assert Solver("rybryb").part_b() == 32


def test_part_b_2():
    assert Solver("vrvbvg").part_b() == 33


def test_part_b_3():
    assert Solver("groovyyoyo").part_b() == 55


def test_part_b_4():
    assert Solver("roygbvroygbvroygbv").part_b() == 103
