# Question 22: Write a program to create a Person class with class methods

class Person:
    population = 0
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.population += 1
    
    @classmethod
    def get_population(cls):
        return cls.population
    
    @classmethod
    def from_birth_year(cls, name, birth_year):
        age = 2024 - birth_year
        return cls(name, age)
    
    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")

# Test class methods
person1 = Person("Alice", 25)
person2 = Person.from_birth_year("Bob", 1995)

person1.display()
person2.display()
print(f"Total population: {Person.get_population()}")
