# Question 12: Write a program to demonstrate class variables

class Student:
    school_name = "ABC School"  # Class variable
    total_students = 0
    
    def __init__(self, name, grade):
        self.name = name  # Instance variable
        self.grade = grade
        Student.total_students += 1
    
    def display(self):
        print(f"Name: {self.name}, Grade: {self.grade}, School: {Student.school_name}")

# Test class variables
student1 = Student("Alice", 10)
student2 = Student("Bob", 11)
student3 = Student("Charlie", 10)

student1.display()
student2.display()
student3.display()
print(f"\nTotal students: {Student.total_students}")
