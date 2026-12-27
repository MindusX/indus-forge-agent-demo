
from pricing import calculate_discount, calculate_average


def test_discount():
    assert calculate_discount(100, 20) == 80


def test_average():
    assert calculate_average([10, 20, 30]) == 20


def test_empty_average():
    assert calculate_average([]) == 0


def test_discount_boundaries():
    assert calculate_discount(100, 0) == 100
    assert calculate_discount(100, 100) == 0
