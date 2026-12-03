# Question 2: Write a program to create a Student class with attributes

class Student:
    def __init__(self, name, roll_no, age):
        self.name = name
        self.roll_no = roll_no
        self.age = age
    
    def display(self):
        print(f"Name: {self.name}")
        print(f"Roll No: {self.roll_no}")
        print(f"Age: {self.age}")

# Create student objects
student1 = Student("Alice", 101, 20)
student2 = Student("Bob", 102, 21)

print("Student 1:")
student1.display()
print("\nStudent 2:")
student2.display()
