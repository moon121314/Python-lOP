numbers = [10, 40, 20, 40, 30]

largest_number = numbers[0]
second_largest = None

for number in numbers:

    if number > largest_number:
        second_largest = largest_number
        largest_number = number

    elif number < largest_number and (
        second_largest is None or number > second_largest
    ):
        second_largest = number

print("Largest:", largest_number)
print("Second largest:", second_largest)