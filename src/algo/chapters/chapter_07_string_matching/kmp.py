"""KMP string matching with a fixed border table."""

#  処理の図示
#  notes/chapters/chapter_07_string_matching/kmp.svg

border = [0, 0, 0, 1, 2, 3, 3, 0]


def search(text: str, pattern: str) -> int | None:
    """Return the index of the first occurrence of pattern in text."""
    i = 0
    j = 0

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1

            if j == len(pattern):
                return i - len(pattern)
        elif j == 0:
            i += 1
        else:
            j = border[j]

    return None
