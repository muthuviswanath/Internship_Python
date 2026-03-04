# Iterable
# list, tuple, set, dictionary, string, range
# iterables internally uses __iter__()

my_colors = ['red', 'green', 'blue', 'yellow', 'magenta', 'cyan']
print(dir(my_colors))

#iterator
# It is an object that has __iter__() as well as __next__()

my_iterator = iter(my_colors)
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))

#implicit iterator
for color in my_colors:
    print(color)

# using iter and next in loops
my_iterator = iter(my_colors)
while True:
    try:
        value = next(my_iterator)
        print(value)
    except StopIteration:
        break
