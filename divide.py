def divide_numbers(a, b):
    """Return the quotient of two numbers with zero-division check."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


if __name__ == "__main__":
    print("Quotient (20 / 4):", divide_numbers(20, 4))
