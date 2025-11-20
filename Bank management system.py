#Bank management system
#Account class to manage individual user account operations
class Account:
    def __init__(self,username,password,balance=0):
        self.username=username
        self.password=password
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        print(f"Deposited {amount},New balance:{self.balance}")
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print(f"Withdrawn {amount},New Balance:{self.balance}")
        else:
            print("Insufficient balance!")
    def check_balance(self):
        print(f"Your current balance is:{self.balance}")
    def mini_statement(self):
        print("Mini statement:")
        print(f"Username:{self.username}")
        print(f"Balance:{self.balance}")
#Bank management class to manage all accounts and user interactions
class BankManagement:
    def __init__(self):
        self.accounts={}   
    def create_account(self):
        username=input("Enter username:")
        password=input("Enter password:")
        if username in self.accounts:
            print("Username already exists!")
        else:
            self.accounts[username]=Account(username,password,0)
            print("Account created successfully!")
    def login(self):
        username=input("Enter your name:")
        password=input("Enter your password:")
        if username in self.accounts:
            user_account=self.accounts[username]
            if user_account.password==password:
                print(f"Login successful! Welcome,{username}")
                return user_account
            else:
                print("Incorrect password!")
        else:
            print("Username not found!")
        return None
    def deposit(self,user_account):
        amount=float(input("Enter deposit amount:"))
        if amount>0:
            user_account.deposit(amount)
        else:
            print("Invalid amount!")
    def withdraw(self,user_account):
        amount=float(input("Enter withdrawl amount:"))
        if amount>0:
            user_account.withdraw(amount)
        else:
            print("Invalid amount!")
    def check_balance(self,user_account):
        user_account.check_balance()
    def mini_statement(self,user_account):
        user_account.mini_statement()
    def exit(self):
        print("Thank you for using our ATM.Goodbye!")
        exit()
# Main part of prog starts here
bank=BankManagement()
#Infinite loop to keep the program running until user exits
while True:
    print("*** Welcome to python ATM***")
    print("1.create Account")
    print("2.Login")
    print("3.Exit")
    choice=input("Enter an option:")

    if choice=="1":
        bank.create_account()
    elif choice=="2":
        user_account=bank.login()
        if user_account:
            #Inner loop for atm menu once user is logged in 
            while True:
                print("\n***Welcome to python ATM*** ")
                print("1.Deposit")
                print("2.withdraw")
                print("3.checkbalance")
                print("4.mini statement")
                print("5.Logout")
                subchoice=input("Enter your choice:")

                if subchoice=="1":
                    bank.deposit(user_account)
                elif subchoice=="2":
                    bank.withdraw(user_account)
                elif subchoice=="3":
                    bank.check_balance(user_account)
                elif subchoice=="4":
                    bank.mini_statement(user_account)
                elif subchoice=="5":
                    print("Logged out successfully.")
                    break
                else:
                    print("Invalid choice,please try again.")
    elif choice =="3":
        bank.exit()
    else:
        print("Invalid choice,please try again.")
