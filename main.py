def greet(name):
    return f"Hello, {name}! Welcome to Software Construction Lab."


def add_numbers(a, b):
    return a + b


def multiply_numbers(a, b):
    return a * b


if __name__ == "__main__":
    print(greet("Syed Zohaib"))
    print("Sum (10 + 5):", add_numbers(10, 5))
    print("Product (4 * 6):", multiply_numbers(4, 6))
