# Question 30: Write a program to create a Circle class with radius validation

class Circle:
    def __init__(self, radius):
        self.__radius = 0
        self.set_radius(radius)
    
    def set_radius(self, radius):
        if radius > 0:
            self.__radius = radius
        else:
            print("Radius must be positive")
    
    def get_radius(self):
        return self.__radius
    
    def area(self):
        return 3.14159 * self.__radius ** 2
    
    def circumference(self):
        return 2 * 3.14159 * self.__radius

# Test circle class
circle = Circle(5)
print(f"Radius: {circle.get_radius()}")
print(f"Area: {circle.area():.2f}")
print(f"Circumference: {circle.circumference():.2f}")

circle.set_radius(-3)  # Invalid
circle.set_radius(7)   # Valid
print(f"New radius: {circle.get_radius()}")
