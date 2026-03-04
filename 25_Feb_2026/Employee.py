class Employee:

    def displayData(self):
        age = int(input("Enter your age: "))
        return age ** 2

e = Employee()
r = e.displayData()
print(r)