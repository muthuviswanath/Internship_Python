import sys
list_of_data = [x for x in range(1000000)]
gen_of_values = (x for x in range(1000000))

print(sys.getsizeof(list_of_data), "bytes")
print(sys.getsizeof(gen_of_values), "bytes")

lst = [x for x in range (10)] # syntax 1: expression for element in iterable
my_tup = (x for x in range(10))
print(lst)


print(next(my_tup))
print(next(my_tup))