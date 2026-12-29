def add(a: int, b: int) -> int:
    """Returns the sum of two integers."""
    return a + b


def subtract(a: int, b: int) -> int:
    """Returns the difference of two integers."""
    return a - b


def multiply(a: int, b: int) -> int:
    """Returns the product of two integers."""
    return a * b


def divide(a: int, b: int) -> float:
    """Returns the quotient of two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


if __name__ == "__main__":
    while True:
        try:
            num = int(input("Enter First Number: "))
        except ValueError:
            print("Invalid Input")
            continue

        operation = input("Please enter operation: ")
        if operation not in ["+", "-", "*", "/"]:
            print("Invalid Input")
            continue

        try:
            num2 = int(input("Enter Second Number: "))
        except ValueError:
            print("Invalid Input")
            continue

        if operation == "+":
            answer = add(num, num2)

        elif operation == "-":
            answer = subtract(num, num2)

        elif operation == "*":
            answer = multiply(num, num2)

        else:
            if num2 == 0:
                print("Can not divide by Zero")
                continue
            answer: float = divide(num, num2)

            print("Answer: ", answer)
        break
