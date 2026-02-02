# Creating a nested list (matrix)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Accessing elements in a nested list
print("Element at matrix[1][2]:", matrix[1][2])   # Prints 6

# Iterating through a nested list
print("All elements in the matrix:")
for row in matrix:
    for elem in row:
        print(elem, end=" ")
    print()   # Newline after each row
