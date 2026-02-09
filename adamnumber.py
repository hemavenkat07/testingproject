def is_adam_number(n):
    # Reverse a number
    def reverse(num):
        return int(str(num)[::-1])

    square_reverse = reverse(n * n)
    reverse_square = reverse(n) ** 2

    return square_reverse == reverse_square


# Test cases
print(is_adam_number(12))   # True
print(is_adam_number(13))   # True
print(is_adam_number(15))   # False