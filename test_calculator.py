from calculator import add, subtract, square


def test_add() -> None:
    assert add(2, 3) == 5


def test_subtract() -> None:
    assert subtract(5, 3) == 2


def test_square_positive() -> None:
    assert square(5) == 25


def test_square_negative() -> None:
    assert square(-3) == 9


def test_square_zero() -> None:
    assert square(0) == 0
