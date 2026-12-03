# Question 19: Write a program to demonstrate method chaining

class Calculator:
    def __init__(self):
        self.result = 0
    
    def add(self, value):
        self.result += value
        return self
    
    def subtract(self, value):
        self.result -= value
        return self
    
    def multiply(self, value):
        self.result *= value
        return self
    
    def divide(self, value):
        if value != 0:
            self.result /= value
        return self
    
    def get_result(self):
        return self.result

# Test method chaining
calc = Calculator()
result = calc.add(10).multiply(5).subtract(20).divide(2).get_result()
print(f"Result: {result}")
