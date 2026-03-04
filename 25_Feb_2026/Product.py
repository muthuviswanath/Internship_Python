class Product:
    def __init__(self, price):
        self.__price = price

    def getPrice(self):
        return self.__price

laptop = Product(65000)
laptop._Product__price = 0
print(laptop._Product__price)