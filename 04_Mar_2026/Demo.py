# def demo():
#     print("Step 1:")
#     yield 10
#
#     print("Step 2:")
#     yield 20
#
#     print("Step 3:")
#     yield 30

def infinite_generator():
    i = 1
    while True:
        yield i
        i += 1

gen = infinite_generator()
print(next(gen))
print(next(gen))
print(next(gen))


# g = demo()
# print(next(g))
# print(next(g))
# print(next(g))
