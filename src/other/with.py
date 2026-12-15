import time
from types import TracebackType


class Timer:
    def __enter__(self) -> Timer:
        print("計測開始")
        self.start = time.perf_counter()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> bool:
        end = time.perf_counter()
        self.elapsed = end - self.start
        print(f"計測終了：{self.elapsed:.4f}s")

        return False


with Timer() as t:
    total = sum(i * i for i in range(5_000_000))

print(f"result: {t.elapsed:.4f}s")
