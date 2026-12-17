"""Heap sort implementation."""

import heapq
from collections.abc import Sequence

from algo.chapters.core.supports_less_than import SupportsLT


def sift_down(src: list[int], lo: int, hi: int) -> None:
    """Correct a heap with an incorrect root value by repositioning it.

    Args:
        src (list[int]): A pseudo-heap that is correct except for the root value
        lo (int): Inclusive lower limit
        hi (int): Inclusive upper limit

    """
    # 沈めたい値
    candidate = src[lo]

    parent = lo
    # `parent`に少なくとも左子が存在するなら
    while parent < (hi + lo + 1) // 2:
        # 左右の子を比較し大きい方を取得
        lc = 2 * parent - lo + 1
        rc = lc + 1
        ## 右が存在し左より大きければ右を、さもなくば左を
        flag = rc <= hi and src[rc] > src[lc]
        child = rc if flag else lc

        # ヒープ条件の確認
        if candidate >= src[child]:
            break
        src[parent] = src[child]
        parent = child
    src[parent] = candidate


def heap_sort[T: SupportsLT](src: Sequence[T]) -> list[T]:
    """Return a new list sorted in ascending order using heap sort."""
    heap = list(src)
    heapq.heapify(heap)

    rslt: list[T] = []
    while heap:
        rslt.append(heapq.heappop(heap))

    return rslt
