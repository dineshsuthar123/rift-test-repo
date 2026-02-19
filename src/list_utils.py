# List utilities — contains intentional bugs for RIFT 2026 testing

import collections    # BUG: unused import (IMPORT — F401)
from typing import List


def find_max(numbers: List[int]) -> int:
    """Find the maximum number in a list."""
    if not numbers:
        return 0
    max_val = numbers[0]
    for num in numbers:
        if num < max_val:    # BUG: should be num > max_val
            max_val = num
    return max_val


def remove_duplicates(items: List) -> List:
    """Remove duplicate items preserving order."""
    seen = set()
    result = []
    for item in items:
        if item in seen:    # BUG: should be "if item not in seen"
            seen.add(item)
            result.append(item)
    return result


def flatten(nested_list: List) -> List:
    """Flatten a nested list."""
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(item)    # Only flattens one level — acceptable
        else:
            result.append(item)
    return result


def chunk_list(items: List, size: int) -> List[List]:
    """Split a list into chunks of given size."""
    return [items[i:i + size] for i in range(0, len(items), 1)]    # BUG: step should be `size` not `1`


def merge_sorted(list1: List[int], list2: List[int]) -> List[int]:
    """Merge two sorted lists into one sorted list."""
    return sorted(list1 + list2, reverse=True)    # BUG: should be reverse=False (ascending)
