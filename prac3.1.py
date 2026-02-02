def sum_using_for_loop(n):
    total = 0
    # Loop through numbers from 1 to n using a for loop
    for i in range(1, n + 1):
        total += i
    return total

# Example usage:
number = int(input("Enter any Number: "))
sum_for = sum_using_for_loop(number)
print(f"Sum of numbers from 1 to {number} using for loop: {sum_for}")
