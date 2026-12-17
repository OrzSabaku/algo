"""Tests for memoized recursive function."""

from typing import TYPE_CHECKING

from algo.chapters.chapter_05_recursion.memoization import recursive

if TYPE_CHECKING:
    import pytest


def test_memoization_n0(capsys: pytest.CaptureFixture[str]) -> None:
    """recursive(0) prints nothing."""
    recursive(0)
    assert capsys.readouterr().out == ""


def test_memoization_fresh_state(capsys: pytest.CaptureFixture[str]) -> None:
    """Each call with default memo starts fresh (no cross-test pollution)."""
    recursive(4)
    out1 = capsys.readouterr().out
    recursive(4)
    out2 = capsys.readouterr().out
    assert out1 == out2
