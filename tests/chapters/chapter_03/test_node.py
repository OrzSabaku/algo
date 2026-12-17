"""Tests for the trial Node dataclass in node.py."""

from algo.chapters.chapter_03_search_hash.node import Node


def test_node_key_and_value() -> None:
    """Node stores its key and value."""
    node = Node("k", 1)
    assert node.key == "k"
    assert node.value == 1
    assert node.next_node is None


def test_node_next_node() -> None:
    """Node can reference the next node."""
    first = Node("a", 1)
    second = Node("b", 2, first)
    assert second.next_node is first
    assert second.key == "b"
    assert second.value == 2
