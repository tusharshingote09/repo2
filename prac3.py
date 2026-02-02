def factorial_with_while_loop(n):
    factorial = 1
    i = 1
    # Loop to calculate factorial using a while loop
    while i <= n:
        factorial *= i
        i += 1
    return factorial

# Example usage:
number = int(input("Enter any number: "))
factorial_while = factorial_with_while_loop(number)
print(f"Factorial of {number} using while loop: {factorial_while}")
