# Lists, Tuples, Dictionaries, Sets
my_list = [1, 2, 3, 4]
my_tuple = (5, 6, 7)
my_dict = {'a': 1, 'b': 2}
my_set = {1, 2, 3, 3}

# Lambda Functions
square = lambda x: x**2
print("Square of 5:", square(5))

# Recursion
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print("Factorial of 5:", factorial(5))

# List Comprehension
squares = [x**2 for x in range(10)]
print("Squares:", squares)

