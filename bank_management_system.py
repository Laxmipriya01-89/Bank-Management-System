# Bank Management System (Simple Console Version)
# Author: Laxmipriya Pradhan

import datetime

class Account:
    def __init__(self, acc_no, name, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append((datetime.datetime.now(), f"Deposited {amount}"))
        return True

    def withdraw(self, amount):
        if amount > self.balance:
            return False
        self.balance -= amount
        self.transactions.append((datetime.datetime.now(), f"Withdrew {amount}"))
        return True

    def get_balance(self):
        return self.balance

    def get_transaction_history(self):
        return self.transactions


class BankManagementSystem:
    def __init__(self):
        self.accounts = {}

    def create_account(self, acc_no, name, balance=0):
        if acc_no in self.accounts:
            return False
        self.accounts[acc_no] = Account(acc_no, name, balance)
        return True

    def deposit(self, acc_no, amount):
        if acc_no not in self.accounts:
            return False
        self.accounts[acc_no].deposit(amount)
        return True

    def withdraw(self, acc_no, amount):
        if acc_no not in self.accounts:
            return False
        return self.accounts[acc_no].withdraw(amount)

    def check_balance(self, acc_no):
        if acc_no not in self.accounts:
            return None
        return self.accounts[acc_no].get_balance()

    def transaction_history(self, acc_no):
        if acc_no not in self.accounts:
            return None
        return self.accounts[acc_no].get_transaction_history()


def main():
    bank = BankManagementSystem()

    while True:
        print("\n--- BANK MANAGEMENT SYSTEM ---")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Transaction History")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            acc_no = input("Enter Account Number: ")
            name = input("Enter Customer Name: ")
            balance = float(input("Enter Initial Balance: "))
            if bank.create_account(acc_no, name, balance):
                print("Account created successfully!")
            else:
                print("Account already exists!")

        elif choice == "2":
            acc_no = input("Enter Account Number: ")
            amount = float(input("Enter Amount to Deposit: "))
            if bank.deposit(acc_no, amount):
                print("Amount Deposited Successfully!")
            else:
                print("Account not found!")

        elif choice == "3":
            acc_no = input("Enter Account Number: ")
            amount = float(input("Enter Amount to Withdraw: "))
            if bank.withdraw(acc_no, amount):
                print("Amount Withdrawn Successfully!")
            else:
                print("Insufficient Balance or Account not found!")

        elif choice == "4":
            acc_no = input("Enter Account Number: ")
            balance = bank.check_balance(acc_no)
            if balance is not None:
                print(f"Current Balance: {balance}")
            else:
                print("Account not found!")

        elif choice == "5":
            acc_no = input("Enter Account Number: ")
            history = bank.transaction_history(acc_no)
            if history is not None:
                print("Transaction History:")
                for t in history:
                    print(t[0], "-", t[1])
            else:
                print("Account not found!")

        elif choice == "6":
            print("Exiting... Thank you!")
            break

        else:
            print("Invalid Choice! Try Again.")


if __name__ == "__main__":
    main()