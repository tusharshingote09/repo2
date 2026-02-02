# Creating a list of integers
numbers = [1, 2, 3, 4, 5]

# Adding elements to the list
numbers.append(6)          # Adds 6 at the end
numbers.insert(0, 0)       # Inserts 0 at the beginning

# Accessing elements in the list
print("First element:", numbers[0])     # First element
print("Last element:", numbers[-1])     # Last element

# Modifying elements in the list
numbers[3] = 10            # Modify 4th element

# Removing elements from the list
removed_element = numbers.pop()         # Removes last element
print("Removed element:", removed_element)

# Iterating through the list
print("All elements:")
for num in numbers:
    print(num, end=" ")
print()                                  # Newline

# Length of the list
print("Length of the list:", len(numbers))

# Checking membership
if 10 in numbers:
    print("10 is in the list")
else:
    print("10 is not in the list")

# List Comprehension
# Creating a list of squares
squares = [x**2 for x in range(1, 6)]
print("List of squares:", squares)

# Creating a list of even numbers
even_numbers = [x for x in range(1, 11) if x % 2 == 0]
print("List of even numbers:", even_numbers)
