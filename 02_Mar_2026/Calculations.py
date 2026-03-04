def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("----------------")
        result = func(*args, **kwargs)
        print("----------------")
        return result
    return wrapper

@my_decorator
def calculate(num):
    return num ** 2

print(calculate(3))