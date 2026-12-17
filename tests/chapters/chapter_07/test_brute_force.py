"""Tests for brute-force string search in brute_force.py."""

from algo.chapters.chapter_07_string_matching.brute_force import search


def test_found_at_start() -> None:
    """Match at the beginning returns 0."""
    assert search("Hello", "He") == 0


def test_found_in_middle() -> None:
    """Match in the middle returns its index."""
    assert search("Hello", "ll") == 2


def test_found_at_end() -> None:
    """Match starting at the last possible position is found."""
    assert search("Hello", "lo") == 3
    assert search("Hello", "Hello") == 0


def test_not_found() -> None:
    """Non-matching pattern returns None."""
    assert search("Hello", "omaeyarimasunesugi") is None
    assert search("Hello", "world") is None


def test_pattern_longer_than_text() -> None:
    """Pattern longer than text returns None."""
    assert search("abc", "abcd") is None


def test_empty_text_and_pattern() -> None:
    """Empty pattern matches at index 0, including empty text."""
    assert search("", "") == 0
    assert search("abc", "") == 0


def test_empty_pattern_with_empty_text_non_matching() -> None:
    """Non-empty pattern with empty text returns None."""
    assert search("", "a") is None


def test_repeated_pattern() -> None:
    """First occurrence of an overlapping pattern is returned."""
    assert search("AAAA", "AA") == 0
    assert search("ABABAB", "ABAB") == 0
