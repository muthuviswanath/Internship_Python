class Counter:
    # implement __iter__() and __next__()

    def __init__(self, limit):
        self.limit = limit
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < self.limit:
            self.current += 1
            return self.current
        else:
            raise StopIteration

c = Counter(5)
# for val in c:
#     print(val)


while True:
    try:
        value = next(c)
        print(value)
    except StopIteration:
        break