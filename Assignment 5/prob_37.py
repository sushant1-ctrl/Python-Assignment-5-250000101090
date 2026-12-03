# Question 37: Write a program to demonstrate decorators with classes

def uppercase_decorator(func):
    def wrapper(self):
        result = func(self)
        return result.upper()
    return wrapper

class Person:
    def __init__(self, name):
        self.name = name
    
    @uppercase_decorator
    def get_name(self):
        return self.name

# Test decorator
person = Person("john doe")
print(f"Name: {person.get_name()}")
