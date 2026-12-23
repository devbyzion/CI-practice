def add(a: int, b: int) -> int:
    """Returns the sum of two integers."""
    return a + b


def subtract(a: int, b: int) -> int:
    """Returns the difference of two integers."""
    return a - b


def multiplication(a: int, b: int) -> int:
    """Returns the product of two integers."""
    return a * b


def division(a: int, b: int) -> float:
    """Returns the quotient of two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b
