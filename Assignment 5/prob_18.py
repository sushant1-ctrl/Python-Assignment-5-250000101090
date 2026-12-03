# Question 18: Write a program to create a Shopping Cart class

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class ShoppingCart:
    def __init__(self):
        self.items = []
    
    def add_item(self, product, quantity):
        self.items.append({'product': product, 'quantity': quantity})
        print(f"Added {quantity} x {product.name}")
    
    def calculate_total(self):
        total = sum(item['product'].price * item['quantity'] for item in self.items)
        return total
    
    def display_cart(self):
        print("\nShopping Cart:")
        for item in self.items:
            print(f"{item['product'].name} - ${item['product'].price} x {item['quantity']}")
        print(f"Total: ${self.calculate_total():.2f}")

# Test shopping cart
cart = ShoppingCart()
cart.add_item(Product("Apple", 1.50), 5)
cart.add_item(Product("Banana", 0.75), 10)
cart.add_item(Product("Orange", 2.00), 3)
cart.display_cart()
