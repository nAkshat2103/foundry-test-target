from calculator import add, subtract, multiply


def test_add() -> None:
    assert add(2, 3) == 5


def test_subtract() -> None:
    assert subtract(5, 3) == 2


def test_multiply_positive() -> None:
    assert multiply(3, 4) == 12


def test_multiply_negative() -> None:
    assert multiply(-2, 3) == -6


def test_multiply_zero() -> None:
    assert multiply(0, 5) == 0
