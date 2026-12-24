import pytest

from calc import add, division, multiplication, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiplication():
    assert multiplication(2, 3) == 6


def test_division():
    assert division(6, 3) == 2


def test_division_by_zero():
    with pytest.raises(ValueError):
        division(6, 0)
