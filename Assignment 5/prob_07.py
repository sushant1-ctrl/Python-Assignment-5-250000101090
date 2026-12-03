# Question 7: Write a program to demonstrate polymorphism

class Bird:
    def fly(self):
        print("Birds can fly")

class Sparrow(Bird):
    def fly(self):
        print("Sparrow flies at low height")

class Eagle(Bird):
    def fly(self):
        print("Eagle flies at great height")

class Penguin(Bird):
    def fly(self):
        print("Penguin cannot fly")

# Test polymorphism
birds = [Sparrow(), Eagle(), Penguin()]

for bird in birds:
    bird.fly()
