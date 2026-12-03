# Question 46: Write a program to demonstrate __call__ method

class Multiplier:
    def __init__(self, factor):
        self.factor = factor
    
    def __call__(self, value):
        return value * self.factor

# Test __call__ method
double = Multiplier(2)
triple = Multiplier(3)

print(f"Double of 5: {double(5)}")
print(f"Triple of 5: {triple(5)}")
print(f"Double of 10: {double(10)}")
