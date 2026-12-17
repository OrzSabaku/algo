"""Practice implementation of context managers."""

import time
from collections.abc import Generator
from contextlib import contextmanager
from types import TracebackType
from typing import Self


class Timer:
    """Context manager that measures elapsed time."""

    def __enter__(self) -> Self:
        """Start timing and return this timer."""
        print("計測開始")
        self.start = time.perf_counter()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> bool:
        """Stop timing and print the elapsed time."""
        end = time.perf_counter()
        self.elapsed = end - self.start
        print(f"計測終了：{self.elapsed:.4f}s")

        return False


with Timer() as t:
    total = sum(i * i for i in range(5_000_000))

print(f"result: {t.elapsed:.4f}s")


@contextmanager
def timer() -> Generator[None]:
    """Context manager that prints elapsed time for a block."""
    print("計測開始")
    start = time.perf_counter()
    try:
        yield
    finally:
        end = time.perf_counter()
        elapsed = end - start
        print(f"計測終了：{elapsed:.4f}s")


with timer():
    sum(range(100000))
