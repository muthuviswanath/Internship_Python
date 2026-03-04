def powers(b,e):
    r = 1
    for i in range (1, e+1):
        r = r * b
    return r

def is_amstrong(n):
    temp = n
    temp2 = n
    count = sum = 0
    while (temp != 0):
        temp //= 10
        count += 1
    while (temp2 != 0):
        digit = temp2 % 10
        sum += powers(digit, count)
        temp2 //= 10
    return True if sum == n else False

print(is_amstrong(11))
