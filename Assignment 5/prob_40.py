# Question 40: Write a program to demonstrate comparison operators overloading

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __eq__(self, other):
        return self.age == other.age
    
    def __lt__(self, other):
        return self.age < other.age
    
    def __gt__(self, other):
        return self.age > other.age
    
    def __str__(self):
        return f"{self.name} ({self.age} years)"

# Test comparison operators
person1 = Person("Alice", 25)
person2 = Person("Bob", 30)
person3 = Person("Charlie", 25)

print(f"{person1} == {person3}: {person1 == person3}")
print(f"{person1} < {person2}: {person1 < person2}")
print(f"{person2} > {person1}: {person2 > person1}")
