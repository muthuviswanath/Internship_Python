#Given a list of names, extract only the names that
# are having exactly 5 characters
lst = ["muthu", "raghu","rohan","pradeep","milton"]
#lst [muthu, raghu, rohan]

new_lst = [n for n in lst if len(lst) == 5]
print(new_lst)

# Given a list of prices, add 18% gst to it and display
# the updated value
prices = [100,125,56.80,765.66]
updated_price = [n * 1.18 for n in prices]
print(updated_price)


# Syntax 1: - map - expression for element in iterable
# Syntax 2: - filter - expression for element in iterable if condition

# Get a number from the user and express the number as
# sum of two prime numbers
# 10
# 10 = 3 + 7
# 10 = 5 + 5
# 10 = 7 + 3


def is_prime(n):
    factor = 0
    for i in range (1,n+1):
        if n % i == 0:
            factor += 1
    return True if factor == 2 else False

num = int(input("Enter a number to express as sum of primes: "))
for i in range(2, num+1):
    if is_prime(i) and is_prime(num-i):
        print(f"{num}  = {i} + {(num-i)}")
