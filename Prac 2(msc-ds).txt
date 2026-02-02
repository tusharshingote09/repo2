# Function to demonstrate relational and logical operators with user input
def demonstrate_operators():
    # Taking input from user
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    # Relational operators
    print(f"\nRelational Operators:")
    print(f"{num1} == {num2} : {num1 == num2}")  # Equality check
    print(f"{num1} != {num2} : {num1 != num2}")  # Not equal check
    print(f"{num1} < {num2}  : {num1 < num2}")    # Less than check
    print(f"{num1} > {num2}  : {num1 > num2}")    # Greater than check
    print(f"{num1} <= {num2} : {num1 <= num2}")  # Less than or equal to check
    print(f"{num1} >= {num2} : {num1 >= num2}")  # Greater than or equal to check

    # Logical operators
    print(f"\nLogical Operators:")
    x = bool(int(input("Enter 1 for True or 0 for False for x: ")))  # Convert input to bool
    y = bool(int(input("Enter 1 for True or 0 for False for y: ")))  # Convert input to bool

    print(f"x = {x}, y = {y}")
    print(f"x and y : {x and y}")  # Logical AND
    print(f"x or y  : {x or y}")   # Logical OR
    print(f"not x    : {not x}")     # Logical NOT for x
    print(f"not y    : {not y}")     # Logical NOT for y

# Calling the function to demonstrate operators
demonstrate_operators()
