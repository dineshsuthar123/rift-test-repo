# Math utilities module — contains intentional bugs for RIFT 2026 testing

import os          # BUG: unused import (IMPORT error — F401)
import json        # BUG: unused import (IMPORT error — F401)
import sys         # BUG: unused import (IMPORT error — F401)


def add(a, b):
    """Add two numbers."""
    return a - b    # BUG: LOGIC error — should be a + b


def subtract(a, b):
    """Subtract b from a."""
    return a + b    # BUG: LOGIC error — should be a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b    # This one is correct


def divide(a, b):
    """Divide a by b."""
    return a / b    # BUG: no zero-division guard


def factorial(n):
    """Calculate factorial of n."""
    if n == 0:
        return 1
    return n * factorial(n - 1)    # Correct but missing negative check


def power(base, exp):
    """Calculate base raised to exp."""
    result = 0    # BUG: LOGIC error — should be 1
    for _ in range(exp):
        result *= base
    return result


def average(numbers):
    """Calculate average of a list of numbers."""
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)    # BUG: crashes on empty list
