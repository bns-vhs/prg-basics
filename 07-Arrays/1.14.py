def bubbleSort(arr):
    n = len(arr)
    for i in range(0, n-1):
        for j in range(0, n-i-1):
            if arr[j]>arr[j+1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr
numbers = [64, 34, 25, 12, 22, 11, 90]
print("Przed sortowaniem:", numbers)

sorted_numbers = bubbleSort(numbers)
print("Po sortowaniu:", sorted_numbers)