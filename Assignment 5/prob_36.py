# Question 36: Write a program to create a singleton class

class Singleton:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        self.value = 0

# Test singleton pattern
obj1 = Singleton()
obj2 = Singleton()

obj1.value = 42
print(f"obj1.value: {obj1.value}")
print(f"obj2.value: {obj2.value}")
print(f"Are they the same object? {obj1 is obj2}")
