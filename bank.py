
import json
class Account:
    def __init__(self, acc_no, name, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("The amount is invalid.")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")
        else:
            print("Insufficient balance.")

    def check_balance(self):
        print(f"Account Balance for {self.name} (Acc No: {self.acc_no}) is ₹{self.balance}")

    def to_dict(self):
        return {
            "acc_no": self.acc_no,
            "name": self.name,
            "balance": self.balance
        }

class BankSystem:
    def __init__(self):
        self.accounts = self.load_accounts()

    def load_accounts(self):
        try:
            with open("accounts.json", 'r') as f:
                data = json.load(f)
                return [Account(**acc) for acc in data]
        except FileNotFoundError:
            return []

    def save_accounts(self):
        with open("accounts.json", "w") as f:
            json.dump([acc.to_dict() for acc in self.accounts], f)

    def find_accounts(self, acc_no):
        for acc in self.accounts:
            if acc.acc_no == acc_no:
                return acc
        return None

    def create_account(self):
        acc_no = input("Enter new account number: ")
        if self.find_accounts(acc_no):
            print("Account already exists.")
            return
        name = input("Enter account holder name: ")
        acc = Account(acc_no, name)
        self.accounts.append(acc)  
        self.save_accounts()
        print("Account created successfully.")

    def perform_deposit(self):
        acc_no = input("Enter your account number: ")
        acc = self.find_accounts(acc_no)
        if acc:
            try:
                amount = float(input("Enter the amount you want to deposit: ₹"))
                acc.deposit(amount)
                self.save_accounts()
            except ValueError:
                print("Invalid input. Please enter a valid number.")
        else:
            print("Account not found.")

    def perform_withdrawal(self):
        acc_no = input("Enter your account number: ")
        acc = self.find_accounts(acc_no)
        if acc:
            try:
                amount = float(input("Enter the amount you want to withdraw: ₹"))
                acc.withdraw(amount)
                self.save_accounts()
            except ValueError:
                print("Invalid input. Please enter a valid number.")
        else:
            print("Account not found.")

    def show_balance(self):
        acc_no = input("Enter your account number: ")
        acc = self.find_accounts(acc_no)
        if acc:
            acc.check_balance()
        else:
            print("Account not found.")
    def show_account_details(self):
        acc_no = input("Enter your account number: ")
        acc = self.find_accounts(acc_no)
        if acc:
            print("\n--- Account Details ---")
            print("Account Number:", acc.acc_no)
            print("Account Holder:", acc.name)
            print("Account Balance: ₹", acc.balance)
        else:
            print("Account not found.")
    def menu(self):
        while True:
            print("\n====== Bank System Menu ======")
            print("1. Create Account")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Check Balance")
            print("5. View Account Details")
            print("6. Exit")
            choice = input("Enter your choice (1-6): ")
            if choice == "1":
                self.create_account()
            elif choice == "2":
                self.perform_deposit()
            elif choice == "3":
                self.perform_withdrawal()
            elif choice == "4":
                self.show_balance()
            elif choice == "5":
                self.show_account_details()
            elif choice == "6":
                self.save_accounts()
                print("Thank you for using the bank system. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")

if __name__ == "__main__":
    bank = BankSystem()
    bank.menu()