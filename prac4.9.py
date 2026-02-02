# Creating a dictionary of course grades
grades = {
    'Alice': 85,
    'Bob': 92,
    'Charlie': 78,
    'David': 88
}

# Updating a value
grades['Alice'] = 87
print("Updated grades:", grades)

# Deleting a key-value pair
del grades['Charlie']
print("Grades after deleting Charlie's entry:", grades)

# Clearing all entries
grades.clear()
print("Cleared grades:", grades)
