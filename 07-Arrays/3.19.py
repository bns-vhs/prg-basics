numbers = [2.5, 14.8, -3.1, 7.0, 19.4, 0.5, 11.2]

threshold = float(input("Enter a value: "))
count = 0

for num in numbers:
    if num > threshold:
        count += 1

print("Array:", numbers)
print(f"Number of elements greater than {threshold}: {count}")