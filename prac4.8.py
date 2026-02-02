# Creating a dictionary of student information
student = {
    'name': 'Alice',
    'age': 20,
    'major': 'Computer Science',
    'gpa': 3.8
}

# Printing the dictionary
print("Student Information:", student)

# Accessing values in the dictionary
print("Name of the student:", student['name'])
print("Age of the student:", student['age'])

# Modifying a value
student['gpa'] = 3.9
print("Updated GPA:", student['gpa'])

# Adding a new key-value pair
student['year'] = 'Junior'
print("Updated Student Information:", student)

# Checking if a key exists
if 'major' in student:
    print("Student's major is", student['major'])

# Iterating through keys and values
print("Keys and Values:")
for key, value in student.items():
    print(key, ":", value)
