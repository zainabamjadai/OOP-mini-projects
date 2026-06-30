# Multi Accounts With Transfer Money Bank Management System
class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def display(self):
        print(f"Name: {self.name}\nBalance: {self.balance}")
    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
            print(f"{self.name} Deposited: {amount}")
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print(f"{self.name} Withdrew: {amount}")
        else:
            print("Insufficient Balance")
    def check_balance(self):
        print(f"{self.name} Total Balance: {self.balance}")

accounts=[]

def create_account(name,balance):
    acc=BankAccount(name,balance)
    accounts.append(acc)
    print(f"Account Created for {name}")

def find_account(name):
    for acc in accounts:
        if acc.name==name:
            return acc
    return None

def deposit_money(name,amount):
    acc=find_account(name)
    if acc:
        acc.deposit(amount)
    else:
        print("No account found")

def withdraw_money(name,amount):
    acc=find_account(name)
    if acc:
        acc.withdraw(amount)
    else:
        print("No account found")

def check_balance(name):
    acc=find_account(name)
    if acc:
        acc.check_balance()
    else:
        print("No account found")

def transfer_money(sender,receiver,amount):
    acc1=find_account(sender)
    acc2=find_account(receiver)
    if acc1 and acc2:
        if amount>0 and acc1.balance>=amount:
            acc1.balance-=amount
            acc2.balance+=amount
            print("Money Transferred Successfully")
        else:
            print("Insufficient balance")
    else:
        print("No Account Found")

def show_all_accounts():
    if len(accounts)==0:
        print("No accounts found")
    else:
        for acc in accounts:
            acc.display()
            print()

def menu():
    print("--- Bank Management System ---")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Transfer Money")
    print("6. Show All Accounts")
    print("7. Exit")

while True:
    menu()
    choice=input("Enter your choice: ")
    if choice=="1":
        name=input("Enter account holder name: ")
        balance=float(input("Enter initial balance: "))
        create_account(name,balance)
    elif choice=="2":
        name=input("Enter account name: ")
        amount=float(input("Enter amount to deposit: "))
        deposit_money(name,amount)
    elif choice=="3":
        name=input("Enter account name: ")
        amount=float(input("Enter amount to withdraw: "))
        withdraw_money(name,amount)
    elif choice=="4":
        name=input("Enter account name: ")
        check_balance(name)
    elif choice=="5":
        sender=input("Enter sender account name: ")
        receiver=input("Enter receiver account name: ")
        amount=float(input("Enter amount to transfer: "))
        transfer_money(sender,receiver,amount)
    elif choice=="6":
        show_all_accounts()
    elif choice=="7":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
