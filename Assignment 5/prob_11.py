# Question 11: Write a program to demonstrate static methods

class MathOperations:
    @staticmethod
    def add(a, b):
        return a + b
    
    @staticmethod
    def multiply(a, b):
        return a * b
    
    @staticmethod
    def power(base, exponent):
        return base ** exponent

# Test static methods (no object needed)
print(f"5 + 3 = {MathOperations.add(5, 3)}")
print(f"5 * 3 = {MathOperations.multiply(5, 3)}")
print(f"2^8 = {MathOperations.power(2, 8)}")
