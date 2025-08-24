def sum_of_squares(numbers):
    return sum([x**2 for x in numbers])

def filter_even(numbers):
    return list(filter(lambda x: x % 2 == 0, numbers))

nums = [1, 2, 3, 4, 5, 6]
print("Sum of squares:", sum_of_squares(nums))
print("Even numbers:", filter_even(nums))
