# Example 1: Basic Set Operations
# Creating a set of integers
set1 = {1, 2, 3, 4, 5}
set2 = {3, 4, 5, 6, 7}

# Printing the sets
print("Set 1:", set1)
print("Set 2:", set2)

# Adding an element to a set
set1.add(6)
print("Set 1 after adding 6:", set1)

# Removing an element from a set
set2.remove(7)
print("Set 2 after removing 7:", set2)

# Checking membership in a set
if 2 in set1:
    print("2 is in Set 1")
else:
    print("2 is not in Set 1")

# Iterating through a set
print("Elements of Set 1:")
for element in set1:
    print(element, end=" ")
print()  # Newline

# Length of a set
print("Length of Set 2:", len(set2))
