# Set comprehension to create a set of squares
squares_set = {x**2 for x in range(1, 6)}
print("Set of squares:", squares_set)

# Set comprehension with condition
odd_squares_set = {x**2 for x in range(1, 6) if x % 2 != 0}
print("Set of odd squares:", odd_squares_set)
