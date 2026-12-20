def is_prime(num):
    if num != 1:
        if num % num == 0 and num % 1 == 0:
            for number in range(2, num):
                if num % number == 0:
                    return False
            return True    
    else:
        return False