def _bubble_sort(arr):
    sorted_arr = []
    for item in arr:
        sorted_arr.append(item)

    n = 0
    for _ in sorted_arr:
        n += 1

    for i in range(n - 1):
        for j in range(n - i - 1):
            if sorted_arr[j] > sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
    return sorted_arr


def second_largest(arr):
    sorted_arr = _bubble_sort(arr)
    n = 0
    for _ in sorted_arr:
        n += 1
    return sorted_arr[n - 2]


def range_diff(arr):
    min_val = arr[0]
    max_val = arr[0]
    for num in arr:
        if num < min_val:
            min_val = num
        if num > max_val:
            max_val = num
    return max_val - min_val


def median(arr):
    sorted_arr = _bubble_sort(arr)
    n = 0
    for _ in sorted_arr:
        n += 1

    mid = n // 2
    if n % 2 == 1:
        return sorted_arr[mid]
    else:
        return (sorted_arr[mid - 1] + sorted_arr[mid]) / 2


def min_max(arr):
    min_val = arr[0]
    max_val = arr[0]
    for num in arr:
        if num < min_val:
            min_val = num
        if num > max_val:
            max_val = num
    return [min_val, max_val]


def array_to_string(arr):
    result = ""
    n = 0
    for _ in arr:
        n += 1

    for i in range(n):
        result += str(arr[i])
        if i < n - 1:
            result += "-"
    return result