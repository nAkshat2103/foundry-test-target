from calculator import add, subtract, absolute_difference


def test_add() -> None:
    assert add(2, 3) == 5


def test_subtract() -> None:
    assert subtract(5, 3) == 2


def test_absolute_difference_order() -> None:
    assert absolute_difference(5, 3) == 2
    assert absolute_difference(3, 5) == 2


def test_absolute_difference_equal() -> None:
    assert absolute_difference(7, 7) == 0


def test_absolute_difference_type_error() -> None:
    import pytest
    with pytest.raises(TypeError):
        absolute_difference(5, '3')
