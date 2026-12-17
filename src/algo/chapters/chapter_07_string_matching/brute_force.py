"""Brute-force string matching."""


def search(text: str, pattern: str) -> int | None:
    """Return the index of the first occurrence of pattern in text."""
    if not pattern:
        return 0

    for i in range(len(text) - len(pattern) + 1):
        if text[i : i + len(pattern)] == pattern:
            return i
    return None
