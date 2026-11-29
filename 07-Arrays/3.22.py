import random

def rand_elem(array):
    index = random.randint(0, len(array) - 1)
    return array[index]

numbers = [10, 20, 30, 40, 50, 60, 70]

print("Array:", numbers)
print("Random elements:")
for _ in range(4):
    print(rand_elem(numbers))