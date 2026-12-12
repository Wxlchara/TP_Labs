class BankAccount:
    def __init__(self, accountNumber, balance=0.0):
        if balance < 0:
            raise ValueError("Invalid balance")
        self.accountNumber = accountNumber
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Invalid amount")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Invalid amount")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

    def getBalance(self):
        return self.balance