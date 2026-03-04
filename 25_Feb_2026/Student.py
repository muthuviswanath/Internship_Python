class Student:

    def setName(self, name):
        self.name = name

    def getName(self):
        return self.name

n = int(input("Enter the number of students: "))
names = []
for i in range(1,n+1):
    s = Student()
    s.name = input("Enter student name: ")
    names.append(s.getName())

print(names)
