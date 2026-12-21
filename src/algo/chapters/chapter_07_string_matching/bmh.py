"""Boyer-Moore-Horspool Method."""


def _build_skip(pattern: str) -> dict[str, int]:
    skip: dict[str, int] = {}
    for i in range(len(pattern) - 1):
        skip[pattern[i]] = len(pattern) - 1 - i
    return skip


def search(text: str, pattern: str) -> int | None:
    """Return the index of the first occurrence of pattern in text."""
    if len(pattern) == 0:
        return 0

    table = _build_skip(pattern)

    # 現在のパターンの配列開始位置
    start = 0

    while start <= len(text) - len(pattern):
        # パターン内の比較位置
        j = len(pattern) - 1
        while j >= 0 and text[start + j] == pattern[j]:
            j -= 1

        if j < 0:
            return start

        start += table.get(text[start + len(pattern) - 1], len(pattern))

    return None

    # text:     X X X X X A B X A B C A B
    #                     ↑   ↑   ↑
    #                   start │   start + m - 1
    #                         │
    #                     start + j
    #
    # pattern:            A B C A B
    #                     0 1 2 3 4
    #                         ↑
    #                         j
    #


if __name__ == "__main__":
    print(search("Hello, World!", "ld"))
    print("Hello, World!".index("ld"))
