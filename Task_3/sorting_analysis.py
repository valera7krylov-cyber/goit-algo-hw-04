import random
import timeit


def insertion_sort(arr):
    """
    Sorts the list using insertion sort.

    This algorithm is simple but inefficient on large datasets.
    It is included to demonstrate how quadratic complexity behaves in practice.
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


def merge_sort(arr):
    """
    Sorts the list using merge sort.

    Recursion is used to split the list into halves until single-element
    lists remain, which are then merged back in sorted order.
    """
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return _merge(left, right)


def _merge(left, right):
    """
    Merges two sorted lists.

    This function is separated to keep merge_sort focused on recursion logic.
    """
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def timsort(arr):
    """
    Uses Python's built-in Timsort.

    Timsort is optimized for real-world data and combines merge sort
    with insertion sort, making it significantly faster in practice.
    """
    return sorted(arr)


def generate_random_data(size):
    """
    Generates random integer data.

    Random data ensures fair comparison between algorithms.
    """
    return [random.randint(0, 1_000_000) for _ in range(size)]

def generate_sorted_data(size):
    """
    Generates already sorted integer data.

    This dataset shows how algorithms behave when the input is already ordered.
    """
    return list(range(size))


def generate_reversed_data(size):
    """
    Generates data sorted in reverse order.

    Reverse-ordered input is often one of the most challenging cases for simple algorithms.
    """
    return list(range(size, 0, -1))

def measure(func, data):
    """
    Measures execution time of a sorting function.

    Using a separate function avoids lambda usage and keeps timeit calls clean.
    """
    return timeit.timeit(lambda: func(data.copy()), number=5) / 5


def benchmark():
    """
    Runs performance tests for all sorting algorithms.

    Each algorithm receives identical data to ensure fair comparison.
    """
    sizes = [1000, 5000, 10000]

    for size in sizes:
        print(f"\nDataset size: {size}")
        datasets = {
            "Random": generate_random_data(size),
            "Sorted": generate_sorted_data(size),
            "Reversed": generate_reversed_data(size),
        }
        for name, data in datasets.items():
            print(f"\nDataset: {name}")

            print(f"Insertion sort: {measure(insertion_sort, data):.5f} seconds")
            print(f"Merge sort:     {measure(merge_sort, data):.5f} seconds")
            print(f"Timsort:        {measure(timsort, data):.5f} seconds")
        


def main():
    """
    Entry point for running benchmarks.

    Separated into its own function to keep the module structure clean.
    """
    benchmark()


if __name__ == "__main__":
    main()
