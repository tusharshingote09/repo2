def reverse_digits_while_loop(num):
    reversed_num = 0
    remaining_digits = num

    # Loop to reverse digits using a while loop
    while remaining_digits > 0:
        last_digit = remaining_digits % 10
        reversed_num = reversed_num * 10 + last_digit
        remaining_digits //= 10

    return reversed_num

# Example usage:
number = int(input("Enter any Number: "))
reversed_for = reverse_digits_while_loop(number)
print(f"Original number: {number}")
print(f"Reversed number using while loop: {reversed_for}")
