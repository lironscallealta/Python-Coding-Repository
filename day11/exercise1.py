def is_prime(num):
    if num != 1:
        if num % num == 0 and num % 1 == 0:
            for number in range(2, num):
                if num % number == 0:
                    return False
            return True    
    else:
        return False


assert is_prime(73) is True
assert is_prime(75) is False
assert is_prime(2) is True
assert is_prime(1) is False
assert is_prime(7) is True
assert is_prime(4) is False

print("All prime number tests passed!")