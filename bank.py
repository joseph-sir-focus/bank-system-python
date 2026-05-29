# Project: Object-Oriented Bank Management System
# Data Structure: Python Classes and Objects
# Description: Manages user balances with real-time deposit/withdrawal mechanics

class BankAccount:
    # The __init__ function sets up the starting ingredients for every new account
    def __init__(self, account_holder, initial_balance=0.0):
        self.holder = account_holder
        self.balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"💰 Deposited: ${amount:.2f}. New Balance: ${self.balance:.2f}")
        else:
            print("❌ Invalid deposit amount!")

    def withdraw(self, amount):
        if amount > self.balance:
            print(f"❌ Insufficient funds! You only have ${self.balance:.2f}")
        elif amount <= 0:
            print("❌ Invalid withdrawal amount!")
        else:
            self.balance -= amount
            print(f"💸 Withdrew: ${amount:.2f}. Remaining Balance: ${self.balance:.2f}")

    def check_balance(self):
        print(f"ℹ️ Account Holder: {self.holder} | Current Balance: ${self.balance:.2f}")


# === MAIN EXECUTION PROGRAM ===
print("=== WELCOME TO ENGINEER'S TRUST BANK ===")
name = input("Enter your name to open an account: ")
user_account = BankAccount(name, 100.0)  # Start them off with a free $100 bonus!

while True:
    print("\n--- MENU ---")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit Program")
    
    choice = input("Select an option (1-4): ")
    
    if choice == "1":
        user_account.check_balance()
    elif choice == "2":
        amt = float(input("Enter deposit amount: "))
        user_account.deposit(amt)
    elif choice == "3":
        amt = float(input("Enter withdrawal amount: "))
        user_account.withdraw(amt)
    elif choice == "4":
        print("Thank you for banking with us. Goodbye!")
        break
    else:
        print("❌ Invalid selection! Choose a number between 1 and 4.")
