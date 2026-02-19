# Tests for list_utils — these will FAIL due to bugs

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.list_utils import find_max, remove_duplicates, flatten, chunk_list, merge_sorted


def test_find_max():
    """Should find the maximum number."""
    assert find_max([3, 1, 4, 1, 5, 9]) == 9    # FAILS: returns 1 (uses < instead of >)


def test_find_max_single():
    """Should work with single element."""
    assert find_max([42]) == 42                   # PASSES


def test_find_max_negative():
    """Should work with negative numbers."""
    assert find_max([-5, -1, -3]) == -1           # FAILS: returns -5


def test_remove_duplicates():
    """Should remove duplicate items."""
    assert remove_duplicates([1, 2, 2, 3, 3, 4]) == [1, 2, 3, 4]  # FAILS: reversed logic


def test_remove_duplicates_no_dupes():
    """Should handle list with no duplicates."""
    assert remove_duplicates([1, 2, 3]) == [1, 2, 3]  # FAILS: returns empty


def test_flatten():
    """Should flatten nested list."""
    assert flatten([[1, 2], [3, 4], 5]) == [1, 2, 3, 4, 5]  # PASSES


def test_chunk_list():
    """Should split into chunks of given size."""
    assert chunk_list([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]  # FAILS: step=1


def test_chunk_single():
    """Should handle chunk size larger than list."""
    assert chunk_list([1, 2], 5) == [[1, 2]]     # PASSES


def test_merge_sorted():
    """Should merge and sort in ascending order."""
    assert merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]  # FAILS: sorted descending


def test_merge_sorted_empty():
    """Should handle empty lists."""
    assert merge_sorted([], [1, 2, 3]) == [1, 2, 3]  # FAILS: sorted descending
