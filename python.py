class Employee:
    def __init__(self, emp_id, name, salary, contact):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
        self.contact = contact


print("Enter details of 5 employees:\n")

employees = []

# Taking input for 5 employees
for i in range(5):
    print("Employee {i+1}:")

    emp_id = int(input("Enter ID number: "))
    name = input("Enter name: ")
    salary = float(input("Enter salary: "))
    contact = input("Enter contact number: ")

    emp = Employee(emp_id, name, salary, contact)
    employees.append(emp)

    print()

# Printing all employee details
print("\nAll Employee Details:\n")
for emp in employees:
    print("ID:", emp.emp_id)
    print("Name:", emp.name)
    print("Salary:", emp.salary)
    print("Contact:", emp.contact)
    print("----------------------")

# Search by ID
search_id = int(input("\nEnter ID to search employee: "))

found = False

for emp in employees:
    if emp.emp_id == search_id:
        print("\nEmployee Found:")
        print("ID:", emp.emp_id)
        print("Name:", emp.name)
        print("Salary:", emp.salary)
        print("Contact:", emp.contact)
        found = True
        break

if not found:
    print("Employee with this ID not found.")