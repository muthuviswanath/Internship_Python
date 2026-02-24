# Objects:
# Real world object is anything that occupies space, has mass,
# which can be seen.
# It is a digital representation of the real world object
# properties are considered as variables
# behaviours are considered as methods
# An object can have multiple references
# A class is required to create an object

# class ClassName:
#           pass

class Product:
    name = "Laptop"
    def __init__(self):
        self.prodid = 10
    """ Product Base Class for products"""

p = Product()
print(Product.__doc__)
print(p.prodid)
print(p.name)
help(Product)#Gives detailed information about the class