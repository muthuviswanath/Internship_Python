def power(a, n):
    if n == 0:
        return 1
    return a * power(a, n - 1)


def count_digits(n):
    if n == 0:
        return 0
    return 1 + count_digits(n//10)

def is_amstrong(n, digit_count):
    if n == 0:
        return 0
    digit = n%10
    return power(digit, digit_count) + is_amstrong(n//10, digit_count)

def ams(n):
    digits = count_digits(n)
    return n == is_amstrong(n, digits)


num = 153
print(ams(num))