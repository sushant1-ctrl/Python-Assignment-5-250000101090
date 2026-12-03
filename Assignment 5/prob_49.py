# Question 49: Write a program to create a custom exception class

class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"Insufficient funds: Balance ${balance}, Attempted withdrawal ${amount}")

class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount
        print(f"Withdrawn ${amount}. New balance: ${self.balance}")

# Test custom exception
account = BankAccount(1000)

try:
    account.withdraw(500)
    account.withdraw(300)
    account.withdraw(500)  # This will raise an exception
except InsufficientFundsError as e:
    print(f"\nError: {e}")
    print(f"Current balance: ${e.balance}")
    print(f"Attempted amount: ${e.amount}")
