import csv
import os
import datetime

DATA_FILE = "accounts.csv"
TRANSACTION_LOG = "transactions.csv"

class BankAccount:
    def __init__(self, acc_no, name, balance, pin):
        self.acc_no = acc_no
        self.name = name
        self.balance = float(balance)
        self.pin = pin

    def check_pin(self, input_pin):
        return self.pin == input_pin 


    def deposit(self, amount):
        self.balance += amount
        print(f"✅ Deposited ₹{amount}. New balance: ₹{self.balance}")
        

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print(f"✅ Withdrew ₹{amount}. New balance: ₹{self.balance}")
        else:
            print("❌ Insufficient balance.")

    def to_list(self):
        return [self.acc_no, self.name, str(self.balance), self.pin]

def log_transaction(acc_no, action):
    with open(TRANSACTION_LOG, "a") as file:
        file.write(f"{datetime.datetime.now()} - Account {acc_no}: {action}\n")

def load_accounts():
    accounts = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if row:
                    accounts.append(BankAccount(*row))
    return accounts

def save_accounts(accounts):
    with open(DATA_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        for acc in accounts:
            writer.writerow(acc.to_list())

def find_account(accounts, acc_no):
    for acc in accounts:
        if acc.acc_no == acc_no:
            return acc
    return None

def generate_account_number(accounts):
    if not accounts:
        return "1001"
    last_acc_no = max(int(acc.acc_no) for acc in accounts)
    return str(last_acc_no + 1)

def create_account(accounts):
    acc_no = generate_account_number(accounts)
    print(f"Generated Account Number: {acc_no}")
    name = input("Enter account holder name: ")
    balance = float(input("Enter initial balance: "))
    pin = input("Set 4-digit PIN: ")
    new_acc = BankAccount(acc_no, name, balance, pin)
    accounts.append(new_acc)
    save_accounts(accounts)
    print("✅ Account created successfully.")

def verify_account(accounts):
    acc_no = input("Enter account number: ")
    acc = find_account(accounts, acc_no)
    if acc:
        pin = input("Enter PIN: ")
        if acc.check_pin(pin):
            return acc
        else:
            print("❌ Incorrect PIN.")
    else:
        print("❌ Account not found.")
    return None


def view_all_accounts(accounts):
    if not accounts:
        print("❌ No accounts found.")
        return
    print("\n📋 All Accounts:")
    for acc in accounts:
        print(f"Account No: {acc.acc_no}, Name: {acc.name}, Balance: ₹{acc.balance}")

def deposit_money(accounts):
    acc = verify_account(accounts)
    if acc:
        amount = float(input("Enter amount to deposit: "))
        acc.deposit(amount)
        save_accounts(accounts)
        log_transaction(acc.acc_no, "deposit")

def withdraw_money(accounts):
    acc = verify_account(accounts)
    if acc:
        amount = float(input("Enter amount to withdraw: "))
        acc.withdraw(amount)
        save_accounts(accounts)
        log_transaction(acc.acc_no, "withdraw")

def delete_account(accounts):
    acc = verify_account(accounts)
    if acc:
        accounts.remove(acc)
        save_accounts(accounts)
        log_transaction(acc.acc_no, "Account deleted")
        print("✅ Account deleted successfully.")

def update_account_name(accounts):
    acc = verify_account(accounts)
    if acc:
        new_name = input("Enter new account holder name: ")
        acc.name = new_name
        save_accounts(accounts)
        log_transaction(acc.acc_no, f"Name changed to {new_name}")
        print("✅ Name updated successfully.")

def search_by_name(accounts):
    name_query = input("Enter name to search: ").lower()
    found = False
    for acc in accounts:
        if name_query in acc.name.lower():
            print(f"Account No: {acc.acc_no}, Name: {acc.name}, Balance: ₹{acc.balance}")
            found = True
    if not found:
        print("❌ No account found with that name.")

def view_account_transaction_history():
    acc_no = input("Enter account number to view transactions: ")
    if os.path.exists(TRANSACTION_LOG):
        with open(TRANSACTION_LOG, "r") as file:
            lines = [line for line in file if f"Account {acc_no}:" in line]
            if lines:
                print(f"\n📄 Transaction History for Account {acc_no}:")
                print("".join(lines))
            else:
                print("ℹ️ No transactions found for this account.")
    else:
        print("📂 No transaction log found.")

def main():
    accounts = load_accounts()
    while True:
        print("\n====== Bank Management System ======")
        print("1. Create Account")
        print("2. View All Accounts")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Delete Account")
        print("6. Update Account Holder Name")
        print("7. Search by Name")
        print("8. View Transaction History of Account")
        print("0. Exit")

        choice = input("Enter your choice (0-9): ")

        if choice == '1':
            create_account(accounts)
        elif choice == '2':
            view_all_accounts(accounts)
        elif choice == '3':
            deposit_money(accounts)
        elif choice == '4':
            withdraw_money(accounts)
        elif choice == '5':
            delete_account(accounts)
        elif choice == '6':
            update_account_name(accounts)
        elif choice == '7':
            search_by_name(accounts)
        elif choice == '8':
            view_account_transaction_history()
        elif choice == '0':
            print("👋 Thank you for using the Bank Management System.")
            break
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

