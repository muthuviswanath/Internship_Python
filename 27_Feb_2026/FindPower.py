# a raised to the power of n
# base raised to the power of exponent

def power(a, n):
    if n == 0:
        return 1
    return a * power(a, n - 1)
print(power(2,7))