# Question 34: Write a program to create a Fraction class

class Fraction:
    def __init__(self, numerator, denominator):
        if denominator == 0:
            raise ValueError("Denominator cannot be zero")
        self.numerator = numerator
        self.denominator = denominator
        self.simplify()
    
    def gcd(self, a, b):
        while b:
            a, b = b, a % b
        return a
    
    def simplify(self):
        common = self.gcd(abs(self.numerator), abs(self.denominator))
        self.numerator //= common
        self.denominator //= common
    
    def __add__(self, other):
        num = self.numerator * other.denominator + other.numerator * self.denominator
        den = self.denominator * other.denominator
        return Fraction(num, den)
    
    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

# Test fraction class
frac1 = Fraction(1, 2)
frac2 = Fraction(1, 3)
frac3 = frac1 + frac2

print(f"{frac1} + {frac2} = {frac3}")
