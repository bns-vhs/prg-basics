def compare(array1, array2):
    if len(array1) != len(array2):
        return False
    for i in range(len(array1)):
        if array1[i] != array2[i]:
            return False
    return True

test_pairs = [
    (["water", "book", "sky"], ["water", "book", "sky"]),
    ([True, False], [True, False, True]),
    ([5, 3, 1], [5, 3, 1]),
    ([3, 2, 1], [3, 2])
]

for arr1, arr2 in test_pairs:
    print("Array1:", " ".join(str(x) for x in arr1))
    print("Array2:", " ".join(str(x) for x in arr2))
    if compare(arr1, arr2):
        print("Comparison: arrays are the same\n")
    else:
        print("Comparison: arrays are different\n")