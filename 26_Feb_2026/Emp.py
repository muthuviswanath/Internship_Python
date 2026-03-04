class Employee:
    def __init__(self, eno, ename, esal):
        self.eno = eno
        self.ename = ename
        self.esal = esal

    def display_Info(self):
        print(f"{self.eno} {self.ename} {self.esal}")

class Payroll:
    def modify_emp_data(self,emp):
        emp.esal = emp.esal + 10000
        emp.display_Info()

e = Employee(100, "Rakesh", 10000)
hr = Payroll()
hr.modify_emp_data(e)