# Question 35: Write a program to demonstrate duck typing

class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class Duck:
    def speak(self):
        return "Quack!"

def animal_sound(animal):
    # Duck typing: if it has a speak() method, we can call it
    print(animal.speak())

# Test duck typing
animals = [Dog(), Cat(), Duck()]

for animal in animals:
    animal_sound(animal)
