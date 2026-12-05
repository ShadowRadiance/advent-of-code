from solutions.day02 import part_a, part_b


def test_part_a_1():
    assert part_a("obbvb") == 16


def test_part_a_2():
    assert part_a("roygbv") == 11


def test_part_a_3():
    assert part_a("vbgyor") == 30


def test_part_a_4():
    assert part_a("vvvvvv") == 35


def test_part_b_1():
    assert part_b("rybryb") == 32


def test_part_b_2():
    assert part_b("vrvbvg") == 33


def test_part_b_3():
    assert part_b("groovyyoyo") == 55


def test_part_b_4():
    assert part_b("roygbvroygbvroygbv") == 103
