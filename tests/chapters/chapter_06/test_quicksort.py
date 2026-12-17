"""Tests for quicksort (migrated from source)."""

import random
from unittest.mock import patch

from algo.chapters.chapter_06_sorting.nlogn import quicksort
from algo.chapters.chapter_06_sorting.nlogn.quicksort import quick_sort, quick_sort2


def test_quick_sort_basic() -> None:
    """quick_sort produces correct result."""
    src = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
    assert quick_sort(src) == sorted(src)


def test_quick_sort2_basic() -> None:
    """quick_sort2 produces correct result."""
    random.seed(0)
    src = random.sample(range(100), 30)
    assert quick_sort2(src) == sorted(src)


def test_quick_sort2_partition_threshold() -> None:
    """Only use insertion sort below the threshold, even for duplicate keys."""
    src = [5, 1, 3, 3, 2, 4]
    with patch.object(quicksort, "shuttle_sort", wraps=quicksort.shuttle_sort) as insertion:
        assert quick_sort2(src, max_partition_len=6) == sorted(src)
    assert insertion.called
    for call in insertion.call_args_list:
        _, left, right = call.args
        assert right - left + 1 < 6


def test_quick_sort2_short_partitions() -> None:
    """Two elements cannot supply three pivot candidates."""
    assert quick_sort2([2, 1], max_partition_len=2) == [1, 2]


def test_quick_sort_empty() -> None:
    """quick_sort handles empty list."""
    assert quick_sort([]) == []


def test_quick_sort2_empty() -> None:
    """quick_sort2 handles empty list."""
    assert quick_sort2([]) == []


def test_quick_sort_single() -> None:
    """quick_sort handles single element."""
    assert quick_sort([42]) == [42]


def test_quick_sort2_single() -> None:
    """quick_sort2 handles single element."""
    assert quick_sort2([99]) == [99]


def test_quick_sort_all_same() -> None:
    """quick_sort handles all-identical elements."""
    assert quick_sort([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_quick_sort2_all_same() -> None:
    """quick_sort2 handles all-identical elements."""
    assert quick_sort2([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_quick_sort_large_random() -> None:
    """quick_sort handles large random input."""
    random.seed(42)
    src = random.sample(range(1000), 200)
    assert quick_sort(src) == sorted(src)


def test_quick_sort2_large_random() -> None:
    """quick_sort2 handles large random input."""
    random.seed(42)
    src = random.sample(range(1000), 200)
    assert quick_sort2(src) == sorted(src)
