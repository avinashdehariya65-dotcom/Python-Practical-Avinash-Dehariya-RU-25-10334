#Bank Account Using Class
class BankAccount:
    
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount Deposited")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount Withdrawn")
        else:
            print("Insufficient Balance")

    def display(self):
        print("Balance:", self.balance)


b = BankAccount(5000)

b.deposit(1000)
b.withdraw(2000)
b.display()