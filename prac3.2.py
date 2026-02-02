def sum_using_while_loop(n):
    total = 0
    i = 1
    # Loop through numbers from 1 to n using a while loop
    while i <= n:
        total += i
        i += 1
    return total

# Example usage:
number = int(input("Enter any Number: "))
sum_while = sum_using_while_loop(number)
print(f"Sum of numbers from 1 to {number} using while loop: {sum_while}")
