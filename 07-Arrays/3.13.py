def occurs(number, array):
    for item in array:
        if item == number:
            return True
    return False

numbers = [15, 38, 7, 23, 14]
user_num = int(input("Number: "))

print("Array:", " ".join(str(x) for x in numbers))

if occurs(user_num, numbers):
    print(f"Result: number {user_num} appears in the array")
else:
    print(f"Result: number {user_num} does not appear in the array")