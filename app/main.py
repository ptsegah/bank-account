from fastapi import FastAPI

app = FastAPI()

# An example of an end-point
# @app.get("/")
# def index ():
#     return "Hey! I'm FastAPI"


@app.get("/bank-account")


# creating a class for a bank account
# some attributes of a bank account include account number, account holder, balance, currency, is active.
# some possible operations include deposit, withdraw, transfer, check balance

class Bank_Account:
    def __init__(
        self,
        account_number: int,
        account_holder: str,
        account_type=str,
        balance=float,
        active=bool,
        account_year=int,
    ):
        self.account_number = account_number
        self.account_holder = account_holder
        self.account_type = account_type
        self.balance = balance
        self.active = True  # Determines the account is dormant
        self.account_year = account_year
        self.current_year = 2026

    # for the different account operators:
    # to visualize things in the class, you need an operator (method)
    def show_account_info(self):
        return f"account_holder = {self.account_holder}, account_number = {self.account_number}, account_type = {self.account_type}, balance = {self.balance}, active ={self.active}"
        
    def show_account_year(self):
        # this is determined by: current year - when the account was established
        return f"Account age = {self.current_year - self.account_year}"

    def deposit(self, amount):  # for making deposits into the account.
        if amount > 0:
            self.balance += amount
            return f"Amount deposited = {amount}"
        else:
            return "INVALID AMOUNT. Try again"

    def withdraw(self, amount):  # function for withdrawing amount from the account
        # for instances when the account is inactive:
        if self.active == False:
            return "This account is inactive. Cannot withdraw"
        else:
            # for instances when the amount to be withdrawn exceeds the account balance
            if amount > self.balance:
                return "Insufficient account balance"
            # for instances when the amount to be withdrawn is less than zero, that's impossible
            elif amount <= 0:
                return "Invalid amount. Try again"
            else:
                self.balance -= amount  ## for instances when there is balance for the amount to be withdrawn.
                return f"Amount withdrawn = {amount}"

    def transfer(self, amount):
        # for instances when the account is inactive:
        if self.active == False:
            return "This account is inactive, hence not withrawal can be completed"
        else:
            if amount <= self.balance:
                self.balance -= amount
                return "Transfer was Successful"
            elif amount <= 0:
                return "Invalid amount. Try again"
            else:
                return "Insufficient Funds"
    
    def makeAccountInactive(self):
        self.active =  False


acc1 = Bank_Account(
    account_number=123455,
    account_holder="Prince Tsegah",
    account_type="Checkings",
    account_year=2010,
    balance=1000,
)
acc2 = Bank_Account(
    account_number=234567,
    account_holder="Michael Abalo",
    account_type="Savings",
    account_year=2000,
    balance=700,
)
acc3 = Bank_Account(
    account_number=345678,
    account_holder="Sunday Nwanyim",
    account_type="Checkings",
    account_year=2015,
    balance=500,
)

acc1.show_account_info()
# acc3.show_account_year()

# acc1.withdraw(10)

# # Deactivate account 1
# acc1.makeAccountInactive()
# acc1.transfer(5)
# acc1.deposit(20)


# acc1.show_account_info()
# acc1.show_account_info(pretty=True)
