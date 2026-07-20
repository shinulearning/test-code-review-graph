"""Simple calculator with intentional issues for code review testing."""

def add(a, b):
    """Add two numbers."""
    return a + b

def subtract(a, b):
    """Subtract b from a."""
    return a - b

def multiply(a, b):
    """Multiply two numbers."""
    return a * b

def divide(a, b):
    """Divide a by b. Bug: no zero division check."""
    return a / b

def power(base, exp):
    """Raise base to exponent."""
    result = 1
    for _ in range(exp):
        result *= base
    return result
