import sys
import time
from functools import lru_cache

sys.setrecursionlimit(10000)

# ── 1-usul: oddiy rekursiya (sekin) ────────────────────────────────
def fib_slow(n: int) -> int:
    if n <= 1:
        return n
    return fib_slow(n - 1) + fib_slow(n - 2)

# ── 2-usul: lru_cache bilan (tez) ──────────────────────────────────
@lru_cache(maxsize=None)
def fib_lru(n: int) -> int:
    if n <= 1:
        return n
    return fib_lru(n - 1) + fib_lru(n - 2)

# ── 3-usul: iterativ (eng tez, xotira O(1)) ────────────────────────
def fib_iter(n: int) -> int:
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

# ── 4-usul: generator (ketma-ket kerak bo'lsa) ─────────────────────
def fib_generator(limit: int):
    a, b = 0, 1
    for _ in range(limit):
        yield a
        a, b = b, a + b

# ── 5-usul: matritsa usuli O(log n) ────────────────────────────────
def mat_mul(A, B):
    return [
        [A[0][0]*B[0][0] + A[0][1]*B[1][0],
         A[0][0]*B[0][1] + A[0][1]*B[1][1]],
        [A[1][0]*B[0][0] + A[1][1]*B[1][0],
         A[1][0]*B[0][1] + A[1][1]*B[1][1]],
    ]

def mat_pow(M, n):
    if n == 1:
        return M
    if n % 2 == 0:
        half = mat_pow(M, n // 2)
        return mat_mul(half, half)
    return mat_mul(M, mat_pow(M, n - 1))

def fib_matrix(n: int) -> int:
    if n <= 1:
        return n
    base = [[1, 1], [1, 0]]
    result = mat_pow(base, n)
    return result[0][1]

# ── tezlikni solishtirish ───────────────────────────────────────────
def benchmark(func, n, label):
    start = time.perf_counter()
    result = func(n)
    elapsed = time.perf_counter() - start
    print(f"  {label:25} fib({n}) = {result} | {elapsed:.6f} sek")

if __name__ == "__main__":
    print("=" * 55)
    print("Kichik son (n=30) — barcha usullar")
    print("=" * 55)
    benchmark(fib_slow,   30, "1) Oddiy rekursiya")
    benchmark(fib_lru,    30, "2) lru_cache")
    benchmark(fib_iter,   30, "3) Iterativ")
    benchmark(fib_matrix, 30, "4) Matritsa O(log n)")

    print("\n" + "=" * 55)
    print("Katta son (n=500) — sekin usulsiz")
    print("=" * 55)
    benchmark(fib_lru,    500, "2) lru_cache")
    benchmark(fib_iter,   500, "3) Iterativ")
    benchmark(fib_matrix, 500, "4) Matritsa O(log n)")

    print("\n" + "=" * 55)
    print("Generator — dastlabki 10 ta Fibonacci soni")
    print("=" * 55)
    print(" ", list(fib_generator(10)))

    print("\nlru_cache statistikasi:", fib_lru.cache_info())
