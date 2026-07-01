from typing import List, Tuple


def find_min_max(arr: List[int]) -> Tuple[int, int]:

    if not arr:
        raise ValueError("Масив не може бути порожнім.")

    if len(arr) == 1:
        return arr[0], arr[0]

    if len(arr) == 2:
        if arr[0] < arr[1]:
            return arr[0], arr[1]
        else:
            return arr[1], arr[0]

    mid = len(arr) // 2

    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])

    minimum = min(left_min, right_min)
    maximum = max(left_max, right_max)

    return minimum, maximum

if __name__ == "__main__":
    test_arrays = [
        [3, 5, 1, 8, 2, 9, 4],
        [10],
        [7, 2],
        [-5, -10, 0, 8, 12, -3],
        [100, 50, 25, 75, 125, 150]
    ]

    for arr in test_arrays:
        minimum, maximum = find_min_max(arr)
        print(f"Масив: {arr}")
        print(f"Мінімум: {minimum}")
        print(f"Максимум: {maximum}")
        print("-" * 40)