# Question 16: Write a program to demonstrate abstract classes

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    
    def area(self):
        return self.length * self.width
    
    def perimeter(self):
        return 2 * (self.length + self.width)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2
    
    def perimeter(self):
        return 2 * 3.14159 * self.radius

# Test abstract classes
rect = Rectangle(5, 3)
circle = Circle(4)

print(f"Rectangle - Area: {rect.area()}, Perimeter: {rect.perimeter()}")
print(f"Circle - Area: {circle.area():.2f}, Perimeter: {circle.perimeter():.2f}")
