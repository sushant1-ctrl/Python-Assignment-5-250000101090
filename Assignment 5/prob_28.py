# Question 28: Write a program to demonstrate single inheritance

class Parent:
    def __init__(self, name):
        self.name = name
    
    def show_parent(self):
        print(f"Parent name: {self.name}")

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age
    
    def show_child(self):
        print(f"Child name: {self.name}, Age: {self.age}")

# Test single inheritance
child = Child("John", 10)
child.show_parent()
child.show_child()
