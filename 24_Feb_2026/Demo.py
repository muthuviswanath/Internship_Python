# A class can have 3 types of variables
# 1. Instance Variables
# 2. Static Variables.txt
# 3. Local Variables
from copyreg import constructor


#A class can have 3 types of methods
# 1. Instance Methods
# 2. Class Methods
# 3. Static Methods

class Student:
    def __init__(self, name, roll,marks):
            self.name = name
            self.roll = roll
            self.marks = marks

    def get_Info(self):
        print(f"{self.name} {self.roll} {self.marks}")

s = Student("Manoj",678,678)
s.get_Info()

#self is the default variable which always points
# to the current invoking object
# using self, the instance variables and methods
# can be accessed.
# It is mandatory to be the first parameter inside
# the constructor or instance method

#Constructor:
# It is a special method
# it is always declared as __init__(self)
# It will automatically gets executed at the time of object
# creation
# Main responsibility of a constructor is to initialize the instance
# variables and create objects
# A constructor will be executed only one per call
# If the constructor is not mentioned explicitly, then python
# compiler automatically provides as new constructor called as
# default constructor

# Methods vs Constructor

# 1. Name of the method can be anything whereas the name of
# the constructor must be __init__(self)
# 2. Methods get executed during the method call whereas the
# constructor gets automatically executed during object creation
#3. A method can be called any number of times per object
# whereas per object a constructor call will be only once
#4. All the necessary business logic are written inside the methods
# whereas inside the constructor we initialize the instance variables
