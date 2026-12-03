# Question 50: Write a program to demonstrate all OOP concepts together

class Person:
    """Base class demonstrating basic OOP"""
    total_people = 0  # Class variable
    
    def __init__(self, name, age):
        self.name = name
        self._age = age  # Protected
        Person.total_people += 1
    
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        if value > 0:
            self._age = value
    
    def display(self):
        print(f"Name: {self.name}, Age: {self._age}")
    
    @staticmethod
    def is_adult(age):
        return age >= 18

class Student(Person):
    """Inheritance and polymorphism"""
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
        self.courses = []
    
    def enroll(self, course):
        self.courses.append(course)
        print(f"{self.name} enrolled in {course}")
    
    def display(self):  # Method overriding
        super().display()
        print(f"Student ID: {self.student_id}")
        print(f"Courses: {', '.join(self.courses)}")

class Teacher(Person):
    """Another inheritance example"""
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject
    
    def display(self):  # Method overriding
        super().display()
        print(f"Subject: {self.subject}")

# Test all concepts
print("=== Comprehensive OOP Demo ===\n")

student = Student("Alice", 20, "S101")
student.enroll("Python Programming")
student.enroll("Data Structures")
student.display()

print("\n" + "-"*40 + "\n")

teacher = Teacher("Dr. Smith", 45, "Computer Science")
teacher.display()

print("\n" + "-"*40 + "\n")

print(f"Total people created: {Person.total_people}")
print(f"Is Alice an adult? {Person.is_adult(student.age)}")

# Property decorator demo
student.age = 21
print(f"Alice's new age: {student.age}")
