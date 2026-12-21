"""Shared tests for string matching algorithms."""

from collections.abc import Callable, Iterator
from itertools import product
from random import Random

import pytest

from algo.chapters.chapter_07_string_matching import bmh, brute_force, kmp

OPTIMIZED_SEARCHES = [
    pytest.param(kmp.search, id="kmp"),
    pytest.param(bmh.search, id="bmh"),
]


@pytest.mark.parametrize(
    "search",
    [pytest.param(brute_force.search, id="brute_force"), *OPTIMIZED_SEARCHES],
)
@pytest.mark.parametrize(
    ("text", "pattern", "expected"),
    [
        ("Hello", "He", 0),
        ("Hello", "ll", 2),
        ("Hello", "lo", 3),
        ("Hello", "Hello", 0),
        ("Hello", "omaeyarimasunesugi", None),
        ("Hello", "world", None),
        ("abc", "abcd", None),
        ("", "", 0),
        ("abc", "", 0),
        ("", "a", None),
        ("AAAA", "AA", 0),
        ("ABABAB", "ABAB", 0),
        ("ABABABC", "ABC", 4),
        ("ABCxxx", "ABC", 0),
        ("xxxABC", "ABC", 3),
        ("ABABAB", "ABC", None),
        ("AB", "ABC", None),
        ("XXXXXABXABCAB", "ABCAB", 8),
    ],
)
def test_search(
    search: Callable[[str, str], int | None],
    text: str,
    pattern: str,
    expected: int | None,
) -> None:
    """Return the first match index or None when the pattern is absent."""
    assert search(text, pattern) == expected


def _short_strings(max_length: int) -> Iterator[str]:
    """Generate every string over A and B up to the given length."""
    for length in range(max_length + 1):
        for chars in product("AB", repeat=length):
            yield "".join(chars)


@pytest.mark.parametrize("search", OPTIMIZED_SEARCHES)
def test_short_strings_against_brute_force(search: Callable[[str, str], int | None]) -> None:
    """Check all short inputs, including empty strings and overlapping matches."""
    patterns = list(_short_strings(5))
    for text in _short_strings(8):
        for pattern in patterns:
            assert search(text, pattern) == brute_force.search(text, pattern), (text, pattern)


@pytest.mark.parametrize("search", OPTIMIZED_SEARCHES)
def test_random_strings_against_brute_force(search: Callable[[str, str], int | None]) -> None:
    """Check longer strings with both guaranteed matches and independent patterns."""
    rng = Random(42)
    alphabet = "ABCあいう"
    for _ in range(500):
        text = "".join(rng.choices(alphabet, k=100))
        length = rng.randint(1, 30)
        start = rng.randint(0, len(text) - length)
        substring = text[start : start + length]
        independent = "".join(rng.choices(alphabet, k=length))
        for pattern in (substring, independent):
            assert search(text, pattern) == brute_force.search(text, pattern), (text, pattern)
