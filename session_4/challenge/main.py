import multiprocessing
import time
from typing import Sequence

def sum_of_squares(numbers: Sequence[int]) -> int:
    """Return the sum of squares for all numbers in the given sequence."""
    return sum(n * n for n in numbers)

def chunk_list(data: list[int], num_chunks: int) -> list[list[int]]:
    """Divide *data* into *num_chunks* roughly equal sublists."""
    chunk_size = max(1, len(data) // num_chunks)
    return [data[i : i + chunk_size] for i in range(0, len(data), chunk_size)]

if __name__ == "__main__":
    # Large list of numbers to process.
    numbers = list(range(1, 101))  # 1 … 100

    # Use as many workers as there are CPU cores (or override manually).
    num_workers = multiprocessing.cpu_count()
    sublists = chunk_list(numbers, num_workers)

    print(f"Numbers  : 1 … {numbers[-1]}  ({len(numbers)} total)")
    print(f"Workers  : {num_workers}")
    print(f"Sublists : {len(sublists)}  "
          f"(sizes: {[len(s) for s in sublists]})\n")

    start = time.perf_counter()

    # Pool.map distributes the sublists across worker processes and collects
    # the return values in the same order as the input.
    with multiprocessing.Pool(processes=num_workers) as pool:
        partial_sums: list[int] = pool.map(sum_of_squares, sublists)

    elapsed = time.perf_counter() - start

    # Combines the per-sublist results on the main process.
    total = sum(partial_sums)

    # Pretty-prints the per-worker breakdown.
    print(f"{'Sublist':<30}  {'Partial sum':>12}")
    print("-" * 45)
    for sublist, partial in zip(sublists, partial_sums):
        label = f"{sublist[0]} … {sublist[-1]}"
        print(f"  [{label}]{'':>{28 - len(label)}}  {partial:>12,}")

    print("-" * 45)
    print(f"  {'Total':>30}  {total:>12,}")

    # Verifies against the closed-form formula  Σ k² = n(n+1)(2n+1)/6
    n = numbers[-1]
    expected = n * (n + 1) * (2 * n + 1) // 6
    status = "✓ correct" if total == expected else f"✗ expected {expected}"
    print(f"\nFormula check  : {status}")
    print(f"Elapsed        : {elapsed:.4f}s")