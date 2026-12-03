# Question 6: Write a program to demonstrate encapsulation

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary  # Private attribute
    
    def get_salary(self):
        return self.__salary
    
    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Invalid salary amount")
    
    def display(self):
        print(f"Employee: {self.name}, Salary: ${self.__salary}")

# Test encapsulation
emp = Employee("Alice", 50000)
emp.display()
print(f"Salary (using getter): ${emp.get_salary()}")
emp.set_salary(60000)
emp.display()
