class BankAccount:

    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        self.balance += amount
        self.history.append(f"Deposited {amount}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            self.history.append(f"Withdrawn {amount}")
        else:
            print("Insufficient Balance")

    def check_balance(self):
        return self.balance

    def calculate_interest(self, rate):
        interest = self.balance * rate / 100
        self.balance += interest
        self.history.append(f"Interest Added {interest}")

    def transfer(self, other_account, amount):
        if amount <= self.balance:
            self.withdraw(amount)
            other_account.deposit(amount)
            self.history.append(f"Transferred {amount} to {other_account.name}")

    def show_history(self):
        for item in self.history:
            print(item)

acc1 = BankAccount("Alice", 1000)
acc2 = BankAccount("Bob", 500)

acc1.deposit(500)
acc1.withdraw(300)
acc1.calculate_interest(5)
acc1.transfer(acc2, 200)

print(acc1.check_balance())
acc1.show_history()