class Employee:
    # created using self inside the constructor
    def __init__(self,name,age):
        self.name = name
        self.age = age

    # created using self inside the instance method
    def properties(self, salary):
        self.salary = salary

    def getData(self):
        print(self.name,self.age,self.salary, self.role)
    def deleteallvals(self):
        del self.salary
        del self.name
        del self.age


emp = Employee("John",220)
emp.properties(10000)
# Outside the class using reference variable
emp.role = "Manager"
emp.getData()
del emp.role

# to delete
# if inside the class del self.variable_name
# if outside the class del ref.variable_name

