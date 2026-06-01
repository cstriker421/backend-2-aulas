import logging
import time

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging

# O(n)
def linear_search(elements: list, target: int) -> bool:
    for element in elements:
        if target == element:
            return True
    return False

# O(n log n)
def binary_search(elements: list, target: int) -> bool:
    ordered_list = sorted(elements)
    left, right = 0, len(ordered_list) - 1

    while left <= right:
        mid = (left + right) // 2
        if ordered_list[mid] == target:
            return True
        elif target > ordered_list[mid]:
            left = mid + 1
        else:
            right = mid - 1

    return False

# O(2^n)
def fibonacci(total_elements:int)-> list:
    for element in range(total_elements):
        if element == 0:
            return 0
        if element == 1:
            return 1
        return fibonacci(element - 1) + fibonacci(element - 2)

# O(n!)
def factorial(number:int) -> int:
    if number <= 1:
        return 1
    return number * factorial(number - 1)

if __name__ == "__main__":
    lst_el = [10, 100, 1_000, 10_000, 100_000, 1_000_000]
    for el in lst_el:
        start = time.perf_counter()
        logger.info(f"Starting binary search for {el} elements")
        elements = list(range(el))
        target = el - 1
        result = binary_search(elements, target)
        end = time.perf_counter()
        logger.info(f"Finished binary search for {el} elements. Time taken: {end - start:.4f} seconds")