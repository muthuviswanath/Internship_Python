# Decorator is a function that adds additional functionality to the existing
# function without disturbing it.

# function
def greet():
    print("Hi")

#nested function
def outer():
    print("Hello")
    def inner():
        print("Bye")
    inner()


#nested function returning a function itself
def outer():
    print("Hello")
    def inner():
        print("Bye")
    return inner

temp_func = outer()
temp_func()

#Step 1: Create a decorator function
def my_decorator(func):
    def wrapper():
        print("Before the Function Call")
        func()
        print("After the Function Call")
    return wrapper
#Step 2: Mention the decoration code
def greet():
    print("Welcome to Python Discussion")


greet_func = my_decorator(greet)
greet_func()

#Decorator with @ - annotations

#Step 1: Create a decorator function
def greetings(func):
    def anything():
        print("Before the Function Call using @")
        func()
        print("After the Function Call using @")
    return anything

#Step 2: Mention the decoration code
@greetings
def hello(msg):
    print(msg)
hello()

