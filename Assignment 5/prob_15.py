# Question 15: Write a program to create a Complex number class

class Complex:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag
    
    def __add__(self, other):
        return Complex(self.real + other.real, self.imag + other.imag)
    
    def __str__(self):
        if self.imag >= 0:
            return f"{self.real} + {self.imag}i"
        else:
            return f"{self.real} - {abs(self.imag)}i"

# Test complex numbers
c1 = Complex(3, 4)
c2 = Complex(1, -2)
c3 = c1 + c2

print(f"Complex 1: {c1}")
print(f"Complex 2: {c2}")
print(f"Sum: {c3}")
