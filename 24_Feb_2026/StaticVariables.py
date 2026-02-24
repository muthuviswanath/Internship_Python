class Student:
    age = 10

    #creating static variable inside the constructor
    def __init__(self):
        Student.name = "Raghav"

    #Creating static variable inside the instance method
    def set_College_Name(self):
        Student.college = "ABCD"

    @classmethod
    def meth(cls):
        cls.marks = 456
        Student.bloodgroup = "B +ve"

    @staticmethod
    def meth2():
        Student.city = "Bengaluru"

print(Student.age)
s = Student()
print(Student.name)
s.set_College_Name()
print(Student.college)
Student.meth()
Student.meth2()
print(Student.marks)
print(Student.bloodgroup)
print(Student.city)