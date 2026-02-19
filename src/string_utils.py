# String utilities — contains intentional bugs for RIFT 2026 testing

import re          # BUG: unused import (IMPORT — F401)
import datetime    # BUG: unused import (IMPORT — F401)


def reverse_string(s):
    """Reverse a string."""
    return s    # BUG: LOGIC error — should be s[::-1]


def capitalize_words(sentence):
    """Capitalize each word in a sentence."""
    words = sentence.split()
    return " ".join(word.lower() for word in words)    # BUG: should be .capitalize() not .lower()


def count_vowels(text):
    """Count vowels in a string."""
    vowels = "aeiou"    # BUG: missing uppercase vowels
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count


def is_palindrome(s):
    """Check if string is a palindrome."""
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned    # BUG: should be cleaned == cleaned[::-1]


def truncate(text, max_length):
    """Truncate text to max_length and add ellipsis."""
    if len(text) > max_length:
        return text[:max_length]    # BUG: should add "..." suffix
    return text
