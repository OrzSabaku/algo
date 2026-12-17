"""Tests for the exhaustive branching queen placement example."""

from typing import TYPE_CHECKING

from algo.chapters.chapter_05_recursion.eight_queen_problem import branching

if TYPE_CHECKING:
    import pytest


def test_set_position_enumerates_all_combinations(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """Enumerate all four placements on a two-column board."""
    monkeypatch.setattr(branching, "COLUMN_COUNT", 2)
    monkeypatch.setattr(branching, "POSITION", [0, 0])
    branching.set_position(0)
    assert capsys.readouterr().out.splitlines() == ["0 0", "0 1", "1 0", "1 1"]
