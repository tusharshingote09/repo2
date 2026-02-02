# Dictionary comprehension to create a dictionary of squares
squares_dict = {x: x**2 for x in range(1, 6)}
print("Dictionary of squares:", squares_dict)

# Dictionary comprehension with condition
even_squares_dict = {x: x**2 for x in range(1, 6) if x % 2 == 0}
print("Dictionary of even squares:", even_squares_dict)
