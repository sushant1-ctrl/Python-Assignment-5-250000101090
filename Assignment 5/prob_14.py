# Question 14: Write a program to demonstrate operator overloading

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)
    
    def __str__(self):
        return f"({self.x}, {self.y})"

# Test operator overloading
p1 = Point(3, 4)
p2 = Point(5, 6)
p3 = p1 + p2  # Uses __add__ method

print(f"Point 1: {p1}")
print(f"Point 2: {p2}")
print(f"Sum: {p3}")
