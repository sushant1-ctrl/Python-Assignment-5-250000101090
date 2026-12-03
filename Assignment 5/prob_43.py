# Question 43: Write a program to create a Restaurant Order System

class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Order:
    order_counter = 0
    
    def __init__(self, customer_name):
        Order.order_counter += 1
        self.order_id = Order.order_counter
        self.customer_name = customer_name
        self.items = []
    
    def add_item(self, menu_item, quantity):
        self.items.append({'item': menu_item, 'quantity': quantity})
    
    def calculate_total(self):
        return sum(item['item'].price * item['quantity'] for item in self.items)
    
    def display_order(self):
        print(f"\nOrder #{self.order_id} - Customer: {self.customer_name}")
        print("-" * 40)
        for item in self.items:
            print(f"{item['item'].name} x {item['quantity']} = ${item['item'].price * item['quantity']:.2f}")
        print("-" * 40)
        print(f"Total: ${self.calculate_total():.2f}")

# Test restaurant order system
order1 = Order("John Doe")
order1.add_item(MenuItem("Burger", 8.99), 2)
order1.add_item(MenuItem("Fries", 3.49), 1)
order1.add_item(MenuItem("Soda", 1.99), 2)
order1.display_order()

order2 = Order("Jane Smith")
order2.add_item(MenuItem("Pizza", 12.99), 1)
order2.display_order()
