# When to use class methods
# @classmethod
# inside a method implementation if we are using
# only the class variables (static variables)
# when the method is created as class method
# the default argument should be cls
# It is possible to call the class methods using object
# or class reference

class Cow:
    cow_count = 0

    def __init__(self):
        Cow.cow_count += 1

    @classmethod
    def noOfCows(cls):
        print(f"Cow count: {cls.cow_count}")

c1 = Cow()
c2 = Cow()
c3 = Cow()
Cow.noOfCows()