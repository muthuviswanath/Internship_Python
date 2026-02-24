employees = {}
def create_employee():
    empid = int(input("Enter the employee ID: "))
    if empid in employees:
        print("Employee already exists")
        return
    name = input("Enter the employee name: ")
    dept = (input("Enter the employee department: "))
    salary = float(input("Enter the employee salary: "))
    employees[empid] = {
        "name":name,
        "dept":dept,
        "salary":salary,
    }
    print("Employee added successfully")

#Total Salary

def total_salary():
    total = sum(emp["salary"] for emp in employees.values())
    print("Total salary: ", total)

#Departmental Statistics
def departmental_statistics():
    while True:
        print("1. Department Average Salary")
        print("2. Department Max Salary")
        print("3. Department wise Count")
        print("4. Exit Statistics Menu")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            dep_avg_sal()
        elif choice == 2:
            pass
            # dep_max_sal()
        elif choice == 3:
            pass
            # dep_emp_count()
        elif choice == 4:
            break
        else:
            print("Invalid choice")

def dep_avg_sal():
    dept_data = {}
    for emp in employees.values():
        dept = emp["dept"]
        dept_data.setdefault(dept,[]).append(emp["salary"])

    for dept, sal in dept_data.items():
        avg = sum(sal)/len(sal)
        print(f"{dept} \t\t Average Salary: {avg}")
    print()
for i in range(1,3):
    create_employee()
total_salary()
departmental_statistics()