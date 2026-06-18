import pytest
from calculator import (
    add, subtract, multiply, divide, power, modulo, DivisionByZeroError
)


def test_add():
    assert add(2, 3) == 5


def test_add_negative():
    assert add(-1, 1) == 0


def test_subtract():
    assert subtract(10, 4) == 6


def test_multiply():
    assert multiply(3, 4) == 12


def test_multiply_by_zero():
    assert multiply(5, 0) == 0


def test_divide():
    assert divide(10, 2) == 5.0


def test_divide_float():
    assert divide(7, 2) == 3.5


def test_divide_by_zero():
    with pytest.raises(DivisionByZeroError):
        divide(5, 0)


def test_power():
    assert power(2, 8) == 256


def test_modulo():
    assert modulo(10, 3) == 1


def test_modulo_by_zero():
    with pytest.raises(DivisionByZeroError):
        modulo(5, 0)
