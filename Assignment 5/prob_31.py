# Question 31: Write a program to demonstrate the use of super() function

class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def make_sound(self):
        print("Some generic animal sound")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Dog")
        self.breed = breed
    
    def make_sound(self):
        super().make_sound()  # Call parent method
        print("Woof! Woof!")

# Test super() function
dog = Dog("Buddy", "Golden Retriever")
print(f"Name: {dog.name}, Species: {dog.species}, Breed: {dog.breed}")
dog.make_sound()
