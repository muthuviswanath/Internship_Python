"""
It is a special function in python that returns an iterator and generates/yields the value lazily
It makes use of yield key word to yield the values instead of return
It generates the values on demand
It is memory efficient
"""

def generate_numbers(a,b):
    return 1
    return 2
    a ** b+ 100 - 123 // 34 % 34
    print("Hi")


generator = generate_numbers(1,2)
print(generator)

def generate_numbers():
    yield 1
    yield 2
    yield 3

generator = generate_numbers()
print(next(generator))
print(next(generator))
print(next(generator))

for i in generator:
    print(i)

# once the next() is exhausted, it becomes useless and hence there won't be any values that it can fetch