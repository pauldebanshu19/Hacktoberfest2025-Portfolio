def is_prime(num):
    """
    Checks if a given number is a prime number.

    Args:
        num (int): The number to check.

    Returns:
        bool: True if the number is prime, False otherwise.
    """
    if num <= 1:
        return False  # Numbers less than or equal to 1 are not prime
    if num <= 3:
        return True  # 2 and 3 are prime numbers
    if num % 2 == 0 or num % 3 == 0:
        return False  # Multiples of 2 or 3 are not prime (except 2 and 3 themselves)

    # Check for factors from 5 onwards with a step of 6
    # This optimization checks numbers of the form 6k ± 1
    i = 5
    while i * i <= num:
        if num % i == 0 or num % (i + 2) == 0:
            return False
        i += 6
    return True

# Example usage:
number_to_check = 29
if is_prime(number_to_check):
    print(f"{number_to_check} is a prime number.")
else:
    print(f"{number_to_check} is not a prime number.")

number_to_check_2 = 10
if is_prime(number_to_check_2):
    print(f"{number_to_check_2} is a prime number.")
else:
    print(f"{number_to_check_2} is not a prime number.")
