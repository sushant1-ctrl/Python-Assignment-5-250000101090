# Question 23: Write a program to demonstrate composition

class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower
    
    def start(self):
        print("Engine started")
    
    def stop(self):
        print("Engine stopped")

class Car:
    def __init__(self, brand, model, horsepower):
        self.brand = brand
        self.model = model
        self.engine = Engine(horsepower)  # Composition
    
    def start(self):
        print(f"{self.brand} {self.model} starting...")
        self.engine.start()
    
    def stop(self):
        print(f"{self.brand} {self.model} stopping...")
        self.engine.stop()

# Test composition
car = Car("Toyota", "Camry", 200)
car.start()
print(f"Engine horsepower: {car.engine.horsepower}")
car.stop()
