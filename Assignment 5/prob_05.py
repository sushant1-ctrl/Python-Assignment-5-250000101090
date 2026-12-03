# Question 5: Write a program to create a Bank Account class

class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: ${amount}. New balance: ${self.balance}")
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn: ${amount}. New balance: ${self.balance}")
        else:
            print("Insufficient funds!")
    
    def check_balance(self):
        print(f"Account holder: {self.account_holder}, Balance: ${self.balance}")

# Test bank account
account = BankAccount("John Doe", 1000)
account.check_balance()
account.deposit(500)
account.withdraw(300)
account.withdraw(1500)
