"""
Handy standard library examples for beginners.

テーマ: 意外と知らない便利な標準ライブラリ（簡単・便利・速度向上）

注意:
- すべて標準ライブラリのみ。
- Python 3.10未満でも動くように pairwise 互換実装を同梱。
"""

from __future__ import annotations

from collections import Counter, deque
import heapq
import bisect
from itertools import accumulate
from functools import lru_cache
from pathlib import Path
import statistics as stats
from concurrent.futures import ThreadPoolExecutor
import time
import timeit


# pairwise の後方互換（Python 3.10+ では標準の pairwise を使用）
try:  # pyright: ignore[reportAttrDefined]
    from itertools import pairwise  # type: ignore[attr-defined]
except Exception:  # pragma: no cover - フォールバック
    def pairwise(iterable):  # type: ignore[misc]
        """S -> (s0,s1), (s1,s2), (s2, s3), ...（簡易実装）"""
        it = iter(iterable)
        try:
            prev = next(it)
        except StopIteration:
            return
        for curr in it:
            yield prev, curr
            prev = curr


def demo_counter() -> None:
    print("[collections.Counter]")
    words = "spam spam ham egg spam ham".split()
    c = Counter(words)
    print(c)  # Counter({'spam': 3, 'ham': 2, 'egg': 1})
    print(c.most_common(2))  # 上位2件


def demo_deque() -> None:
    print("[collections.deque] 固定長移動平均（O(1)でpopleft）")
    def moving_average(seq, k):
        dq, s = deque(), 0.0
        for x in seq:
            dq.append(x)
            s += x
            if len(dq) > k:
                s -= dq.popleft()
            if len(dq) == k:
                yield s / k

    print(list(moving_average([1, 2, 3, 4, 5, 6], 3)))


def demo_heapq() -> None:
    print("[heapq] 上位/下位K選抜（O(n log k)）")
    nums = [5, 1, 8, 3, 10, 2, 7]
    print(heapq.nlargest(3, nums))  # [10, 8, 7]
    print(heapq.nsmallest(2, nums))  # [1, 2]


def demo_bisect() -> None:
    print("[bisect] ソート済みを保ちながら挿入/探索（O(log n)）")
    data: list[int] = []
    for x in [5, 3, 8, 6]:
        bisect.insort(data, x)
    print(data)  # [3, 5, 6, 8]
    i = bisect.bisect_left(data, 6)
    print(i, data[i])  # 2 6


def demo_itertools() -> None:
    print("[itertools] pairwise / accumulate（C実装で高速）")
    nums = [1, 3, 6, 10]
    print(list(pairwise(nums)))  # [(1, 3), (3, 6), (6, 10)]
    print(list(accumulate(nums)))  # 累積和: [1, 4, 10, 20]


@lru_cache(maxsize=None)
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def demo_lru_cache() -> None:
    print("[functools.lru_cache] メモ化で高速化")
    print(fib(35))
    print(fib.cache_info())


def demo_pathlib() -> None:
    print("[pathlib] 直感的なパス操作と検索")
    root = Path(".")
    small_txts = [str(p) for p in root.rglob("*.txt") if p.stat().st_size < 1024]
    print(small_txts[:5])  # 多すぎる出力を避けるため先頭のみ


def demo_statistics() -> None:
    print("[statistics] 平均・中央値・最頻値")
    nums = [1, 2, 2, 3, 4]
    print(stats.mean(nums), stats.median(nums), stats.mode(nums))


def io_bound(n: int) -> int:
    time.sleep(0.2)  # I/O待ちを模擬
    return n * n


def demo_concurrent_futures() -> None:
    print("[concurrent.futures] I/O並列で体感速度向上")
    with ThreadPoolExecutor() as ex:
        print(list(ex.map(io_bound, range(8))))


def demo_timeit() -> None:
    print("[timeit] その場で速度比較")
    setup = "data = list(range(1000))"
    py_loop = "s = 0\nfor x in data:\n    s += x*x"
    gen_expr = "sum(x*x for x in data)"
    map_expr = "sum(map(lambda x: x*x, data))"
    for label, stmt in [("for", py_loop), ("gen", gen_expr), ("map", map_expr)]:
        t = min(timeit.repeat(stmt, setup=setup, repeat=3, number=200))
        print(label, f"{t:.4f}s")


def main() -> None:
    demo_counter()
    demo_deque()
    demo_heapq()
    demo_bisect()
    demo_itertools()
    demo_lru_cache()
    demo_pathlib()
    demo_statistics()
    demo_concurrent_futures()
    demo_timeit()


if __name__ == "__main__":
    main()

