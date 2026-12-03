# Question 10: Write a program to create a Vehicle class hierarchy

class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def display(self):
        print(f"Brand: {self.brand}, Model: {self.model}")

class Car(Vehicle):
    def __init__(self, brand, model, num_doors):
        super().__init__(brand, model)
        self.num_doors = num_doors
    
    def display(self):
        super().display()
        print(f"Type: Car, Doors: {self.num_doors}")

class Bike(Vehicle):
    def __init__(self, brand, model, bike_type):
        super().__init__(brand, model)
        self.bike_type = bike_type
    
    def display(self):
        super().display()
        print(f"Type: Bike, Category: {self.bike_type}")

# Test vehicle hierarchy
car = Car("Toyota", "Camry", 4)
bike = Bike("Yamaha", "R15", "Sport")

print("Car Details:")
car.display()
print("\nBike Details:")
bike.display()
