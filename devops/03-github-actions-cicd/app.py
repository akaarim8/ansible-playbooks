# Simple app to demonstrate CI/CD testing
# This app has functions that we'll test with pytest

def add(a, b):
    """Add two numbers together."""
    return a + b


def subtract(a, b):
    """Subtract b from a."""
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide a by b. Raises error if b is zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b


def is_even(n):
    """Check if a number is even."""
    return n % 2 == 0


def greet(name):
    """Return a greeting message."""
    if not name:
        return "Hello, stranger!"
    return f"Hello, {name}!"


# Main entry point
if __name__ == "__main__":
    print(greet("DevOps Engineer"))
    print(f"2 + 3 = {add(2, 3)}")
    print(f"10 - 4 = {subtract(10, 4)}")
