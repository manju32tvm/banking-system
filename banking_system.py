# Module 03 - Object-Oriented Python
# Banking System - Encapsulation, Inheritance, Polymorphism, Abstraction

from abc import ABC, abstractmethod
from datetime import datetime

# 1. ABSTRACTION - Abstract Class
class Account(ABC):
    def __init__(self, account_no, holder_name, balance=0):
        self.account_no = account_no
        self.holder_name = holder_name
        # ENCAPSULATION - private variable
        self.__balance = balance
        self.transactions = []

    # ENCAPSULATION - Getter
    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self._add_transaction(f"Deposit: +Rs.{amount}")
            print(f"Rs.{amount} Deposited. Balance: Rs.{self.__balance}")
        else:
            print("Invalid Amount!")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self._add_transaction(f"Withdraw: -Rs.{amount}")
            print(f"Rs.{amount} Withdrawn. Balance: Rs.{self.__balance}")
        else:
            print("Insufficient Balance or Invalid Amount!")

    def _add_transaction(self, text):
        date = datetime.now().strftime("%d-%m-%Y %H:%M")
        self.transactions.append(f"{date} | {text}")

    def show_history(self):
        print(f"\n--- Transaction History - {self.holder_name} ---")
        for t in self.transactions:
            print(t)
        print(f"Current Balance: Rs.{self.__balance}")

    # ABSTRACT METHOD - must be implemented by child
    @abstractmethod
    def account_type(self):
        pass

# 2. INHERITANCE - SavingsAccount inherits Account
class SavingsAccount(Account):
    def __init__(self, account_no, holder_name, balance=0):
        super().__init__(account_no, holder_name, balance)
        self.interest_rate = 4.5

    # POLYMORPHISM - same method, different behaviour
    def account_type(self):
        return "Savings Account"

    def add_interest(self):
        interest = self.get_balance() * self.interest_rate / 100
        self.deposit(interest)
        print(f"Interest Added: Rs.{interest}")

# 3. INHERITANCE - CurrentAccount
class CurrentAccount(Account):
    def account_type(self):
        return "Current Account"

# --- MAIN PROGRAM ---
if __name__ == "__main__":
    print("=== PYTHON BANKING SYSTEM ===")
    
    acc1 = SavingsAccount("S101", "Manju", 5000)
    print(f"Account: {acc1.holder_name} | Type: {acc1.account_type()}")
    
    acc1.deposit(2000)
    acc1.withdraw(1000)
    acc1.add_interest()
    acc1.show_history()

    print("\n--- Polymorphism Demo ---")
    acc2 = CurrentAccount("C102", "Anu", 10000)
    print(f"Account: {acc2.holder_name} | Type: {acc2.account_type()}")
    acc2.deposit(5000)
    acc2.show_history()
