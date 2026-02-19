# Tests for math_utils — these will FAIL due to bugs in the source

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.math_utils import add, subtract, multiply, divide, power, average


def test_add():
    """Should add two numbers correctly."""
    assert add(2, 3) == 5        # FAILS: returns -1 (a - b instead of a + b)


def test_add_negative():
    """Should handle negative numbers."""
    assert add(-1, -2) == -3     # FAILS: returns 1


def test_subtract():
    """Should subtract correctly."""
    assert subtract(10, 3) == 7  # FAILS: returns 13 (a + b instead of a - b)


def test_multiply():
    """Should multiply correctly."""
    assert multiply(4, 5) == 20  # PASSES


def test_divide():
    """Should divide correctly."""
    assert divide(10, 2) == 5.0  # PASSES


def test_divide_by_zero():
    """Should handle division by zero gracefully."""
    try:
        result = divide(10, 0)
        assert False, "Should have raised an exception"
    except ZeroDivisionError:
        pass  # Expected


def test_power():
    """Should calculate power correctly."""
    assert power(2, 3) == 8     # FAILS: returns 0 (initialized to 0)


def test_power_zero():
    """Anything to the power of 0 should be 1."""
    assert power(5, 0) == 1     # FAILS: returns 0


def test_average():
    """Should calculate average."""
    assert average([1, 2, 3, 4, 5]) == 3.0  # PASSES


def test_average_empty():
    """Should handle empty list."""
    try:
        average([])
        assert False, "Should have raised an exception"
    except ZeroDivisionError:
        pass  # Expected — but technically should be handled
