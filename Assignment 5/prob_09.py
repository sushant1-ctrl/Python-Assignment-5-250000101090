# Question 9: Write a program to demonstrate constructor overloading (using default arguments)

class Rectangle:
    def __init__(self, length=0, width=0):
        self.length = length
        self.width = width
    
    def area(self):
        return self.length * self.width
    
    def display(self):
        print(f"Rectangle - Length: {self.length}, Width: {self.width}, Area: {self.area()}")

# Test constructor with different arguments
rect1 = Rectangle()  # No arguments
rect2 = Rectangle(5)  # One argument
rect3 = Rectangle(5, 3)  # Two arguments

rect1.display()
rect2.display()
rect3.display()
