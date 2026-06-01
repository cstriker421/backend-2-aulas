import multiprocessing
import time

def factorial(n: int) -> int:
    """Recursively compute the factorial of n."""
    if n < 0:
        raise ValueError(f"Factorial is not defined for negative numbers, got {n}")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

def compute_and_print_factorial(n: int) -> None:
    """Compute the factorial of n and print the result.

    This function is the entry point for each spawned process.
    """
    result = factorial(n)
    print(f"factorial({n:>2}) = {result}  [PID: {multiprocessing.current_process().pid}]")

if __name__ == "__main__":
    numbers = [0, 1, 5, 7, 10, 12, 15]

    print(f"Computing factorials for: {numbers}\n")

    start = time.perf_counter()

    processes: list[multiprocessing.Process] = []
    for number in numbers:
        p = multiprocessing.Process(target=compute_and_print_factorial, args=(number,))
        processes.append(p)
        p.start()

    # Waits for every process to finish before continuing.
    for p in processes:
        p.join()

    elapsed = time.perf_counter() - start
    print(f"\nAll {len(numbers)} processes finished in {elapsed:.4f}s")