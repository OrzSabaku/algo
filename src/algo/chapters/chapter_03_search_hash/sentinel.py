"""Linear search (sentinel) with profiling."""

import cProfile
from collections.abc import Sequence
from typing import TypeVar

# index_of と index_of2 で、TypeVar と型パラメーター構文を比較する。
# TypeVar に渡す名前は、型チェッカーが扱う変数名と一致させる。
T = TypeVar("T")

# ジェネリクスの本質は、型を縛ることではなく、「同じ型だと型チェッカーに明示すること」にある。`C++`のテンプレートそのものだ。
# ここでは`seq`（の中身）と`key`が"同じ型"だとチェッカーに明示している。ここでは違うが、返り値も場合によっては同じ型だと主張できる。
# 型を縛るのは、あくまで`TypeVar`の偶有性に過ぎない。


def index_of(seq: Sequence[T], key: T) -> int | None:  # noqa: UP047
    """Return the index of key in seq by using a sentinel linear search."""
    # `Sequence`は`list`や`tuple`や`str`が含まれている。引数`seq`はどの型でも許容できる。これが共変性である。高校数学の必要条件の感覚に近い。

    seq_list = list(seq)
    original_length = len(seq_list)
    seq_list.append(key)
    for index, e in enumerate(seq_list):
        if e == key:
            return index if index < original_length else None

    return None


def index_of2[U](seq: Sequence[U], key: U) -> int | None:
    """Return the index of key in seq by using a generic sentinel search."""
    # 型の上限やらを指定しないなら、こんな感じの省略記法がある。

    seq_list = list(seq)
    original_length = len(seq_list)
    seq_list.append(key)
    for index, e in enumerate(seq_list):
        if e == key:
            return index if index < original_length else None

    return None


if __name__ == "__main__":
    SAMPLE_TEXT = "Hello, World!"
    cProfile.run("index_of2(SAMPLE_TEXT, 'o')")
    print(f"{len(SAMPLE_TEXT) = }")
    print(f"{index_of2(SAMPLE_TEXT, 'i') = }")
    print(f"{SAMPLE_TEXT = }")
