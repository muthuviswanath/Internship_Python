class Student:
    age = 10

    #creating static variable inside the constructor
    def __init__(self):
        Student.name = "Raghav"

    #Creating static variable inside the instance method
    def set_College_Name(self):
        Student.college = "ABCD"

    @classmethod
    def meth(bts):
        bts.marks = 456
        Student.bloodgroup = "B +ve"

    @staticmethod
    def meth2():
        Student.city = "Bengaluru"

    @staticmethod
    def displayData():
        print(Student.marks)

print(Student.age)
s = Student()
print(Student.name)
s.set_College_Name()
print(Student.college)
Student.meth()
Student.meth2()
print(Student.marks)
Student.marks = 100
print(Student.marks)
Student.displayData()
print(Student.bloodgroup)
print(Student.city)

stu = Student()
print(stu.marks)