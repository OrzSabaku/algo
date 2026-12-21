"""KMP string matching with a fixed border table."""

#  処理の図示
#  notes/chapters/chapter_07_string_matching/kmp.svg


def _build_border(pattern: str) -> list[int]:
    """Return the border of given pattern."""
    border = [0] * (len(pattern) + 1)

    i = 1
    j = 0

    while i < len(pattern):
        if pattern[i] == pattern[j]:
            i += 1
            j += 1
            border[i] = j
        elif j == 0:
            i += 1
            border[i] = j
        else:
            j = border[j]

    return border


def search(text: str, pattern: str) -> int | None:
    """Return the index of the first occurrence of pattern in text."""
    if len(pattern) == 0:
        return 0

    border = _build_border(pattern)
    i = 0
    j = 0

    while i < len(text):
        if text[i] == pattern[j]:
            # 一致していたら両方次の文字をみる
            i += 1
            j += 1

            if j == len(pattern):
                # 最後まで一致していれば返す
                return i - len(pattern)
        elif j == 0:
            # 1文字もjが進まないということは，一致する境界がないので，iを進める
            i += 1
        else:
            # 何かしら境界が一致していればそれだけ進める
            j = border[j]

    return None
    # j == 0以降の分岐がよくわかんなかったんですが，iが増えるのはどこか，jはどういう挙動を取るかを考えるとちょっとわかりました．


if __name__ == "__main__":
    rslt = search("HELLO, WORLD!", "WORLD")
    print(rslt == "HELLO, WORLD!".index("WORLD"))
