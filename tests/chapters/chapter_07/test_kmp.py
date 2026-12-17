"""Tests for KMP string search in kmp.py."""

from algo.chapters.chapter_07_string_matching.kmp import search


def test_found_after_fallback() -> None:
    """Match is found after a mismatch triggers the border fallback."""
    assert search("ABABABC", "ABC") == 4


def test_found_at_start() -> None:
    """Match at the beginning returns 0."""
    assert search("ABCxxx", "ABC") == 0


def test_found_at_end() -> None:
    """Match starting at the last possible position is found."""
    assert search("xxxABC", "ABC") == 3


def test_not_found() -> None:
    """Non-matching pattern returns None."""
    assert search("ABABAB", "ABC") is None


def test_pattern_longer_than_text() -> None:
    """Pattern longer than text returns None."""
    assert search("AB", "ABC") is None
