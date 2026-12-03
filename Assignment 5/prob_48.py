# Question 48: Write a program to demonstrate data hiding with private attributes

class BankAccount:
    def __init__(self, account_number, balance):
        self.__account_number = account_number  # Private
        self.__balance = balance  # Private
        self.__transaction_history = []  # Private
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.__transaction_history.append(f"Deposited: ${amount}")
            return True
        return False
    
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.__transaction_history.append(f"Withdrawn: ${amount}")
            return True
        return False
    
    def get_balance(self):
        return self.__balance
    
    def get_transaction_history(self):
        return self.__transaction_history.copy()

# Test data hiding
account = BankAccount("123456", 1000)
print(f"Initial balance: ${account.get_balance()}")

account.deposit(500)
account.withdraw(200)

print(f"Current balance: ${account.get_balance()}")
print("Transaction history:")
for transaction in account.get_transaction_history():
    print(f"  - {transaction}")

# Try to access private attribute (will fail)
try:
    print(account.__balance)
except AttributeError:
    print("\nCannot directly access private attribute __balance")
