# Question 45: Write a program to create an Employee Management System

class Employee:
    def __init__(self, emp_id, name, position, salary):
        self.emp_id = emp_id
        self.name = name
        self.position = position
        self.salary = salary
    
    def display(self):
        print(f"ID: {self.emp_id}, Name: {self.name}, Position: {self.position}, Salary: ${self.salary}")

class EmployeeManagement:
    def __init__(self):
        self.employees = []
    
    def add_employee(self, employee):
        self.employees.append(employee)
        print(f"Added employee: {employee.name}")
    
    def remove_employee(self, emp_id):
        for emp in self.employees:
            if emp.emp_id == emp_id:
                self.employees.remove(emp)
                print(f"Removed employee: {emp.name}")
                return
        print(f"Employee with ID {emp_id} not found")
    
    def find_employee(self, emp_id):
        for emp in self.employees:
            if emp.emp_id == emp_id:
                return emp
        return None
    
    def display_all(self):
        print("\nAll Employees:")
        for emp in self.employees:
            emp.display()

# Test employee management system
ems = EmployeeManagement()
ems.add_employee(Employee(101, "Alice", "Developer", 75000))
ems.add_employee(Employee(102, "Bob", "Designer", 65000))
ems.add_employee(Employee(103, "Charlie", "Manager", 85000))
ems.display_all()

emp = ems.find_employee(102)
if emp:
    print("\nFound employee:")
    emp.display()
