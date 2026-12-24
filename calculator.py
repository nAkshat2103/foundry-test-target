"""Arithmetic helpers for the Foundry test target."""


def add(a: int, b: int) -> int:
    return a + b


def subtract(a: int, b: int) -> int:
    return a - b


def square(a: int) -> int:
    """Return the square of an integer.

    Parameters
    ----------
    a : int
        The integer to square.

    Returns
    -------
    int
        The square of ``a``.
    """
    return a * a
