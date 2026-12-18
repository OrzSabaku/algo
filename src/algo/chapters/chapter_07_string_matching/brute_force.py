"""Brute-force string matching."""


def search(text: str, pattern: str) -> int | None:
    """Return the index of the first occurrence of pattern in text."""
    if not pattern:
        return 0

    for i in range(len(text) - len(pattern) + 1):
        if text[i : i + len(pattern)] == pattern:
            return i
    return None


# 照合回数について
# 初回の実装では，range(len(text) - len(pattern))としており，回数が一回不足していた．
# これはoff-by-one error, OBOEと呼ばれる初歩的なミスである．
#
# 例えば
#
# text = "ABCDE"
# pattern = "DE"
#
# のとき，len(text) == 5, len(pattern) == 2，つまりrange(3)となるわけだが，
#
# 0 AB 実行される
# 1 BC 実行される
# 2 CD 実行される
# 3 DE 実行されない！
#
# となり，最後の照合が行われず死ぬ．
#
# ここで重要なのは，5 - 2 = 3という勘定自体は間違っていないこと．
# ただ，3とは最後の照合1であって，照合可能な位置の総数ではない．
#
# テキスト長をn，パターン長をm，照合開始位置をiとして
# テキスト末尾文字は
# n - 1
# 一方，照合対象の最後の文字の添字は
# i + m - 1
# よって，照合対象がテキストからはみ出さない条件は
# i + m - 1 <= n - 1
# 整理すると
# (0 <=) i <= n - m
#
# ただPythonではrangeは末尾を含まないので
# i < n - m + 1
# となる．
#
# OBOEは典型的に「植木算」に現れる．
# 10mの線に1本ずつ木を植えるとき，必要になる苗の数は11本だ．
# 初期位置にすでに1つ存在するため，移動できる回数より配置できる位置の数が増える．
# 一般に，aからbまでの整数の個数は
# b - a + 1
# である．
# https://www.cs.utexas.edu/~EWD/transcriptions/EWD08xx/EWD831.html
