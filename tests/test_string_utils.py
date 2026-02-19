# Tests for string_utils — these will FAIL due to bugs

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.string_utils import reverse_string, capitalize_words, count_vowels, is_palindrome, truncate


def test_reverse_string():
    """Should reverse a string."""
    assert reverse_string("hello") == "olleh"    # FAILS: returns "hello"


def test_reverse_empty():
    """Should handle empty string."""
    assert reverse_string("") == ""              # PASSES (trivially)


def test_capitalize_words():
    """Should capitalize each word."""
    assert capitalize_words("hello world") == "Hello World"  # FAILS: returns "hello world"


def test_count_vowels():
    """Should count all vowels including uppercase."""
    assert count_vowels("Hello World") == 3      # FAILS: returns 2 (misses 'E')


def test_count_vowels_lowercase():
    """Should count lowercase vowels."""
    assert count_vowels("hello") == 2            # PASSES


def test_is_palindrome():
    """Should detect palindromes."""
    assert is_palindrome("racecar") == True       # PASSES (bug not caught here)


def test_is_palindrome_false():
    """Should return False for non-palindromes."""
    assert is_palindrome("hello") == False        # FAILS: returns True (compares with self)


def test_truncate():
    """Should truncate and add ellipsis."""
    assert truncate("Hello World", 5) == "Hello..."  # FAILS: returns "Hello" (no "...")


def test_truncate_short():
    """Should not truncate short strings."""
    assert truncate("Hi", 10) == "Hi"            # PASSES
