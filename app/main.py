from fastapi import FastAPI
from bank_account import Bank_Account

app = FastAPI()

# An example of an end-point
@app.get("/")
def index ():
    return "Hey! I'm FastAPI. Let's do a banking transaction"

acc = Bank_Account("AZ10034", "Big Mike", "Checkings", 1000.0, True, 2022)

@app.get("/bank-account/show-info")
def show_account_info():
    return acc.show_account_info()

@app.get("/bank-account/deposit")
def deposit(amount: float):
    # make deposit
    acc.deposit(amount)

    return {
        "message": "Deposit successful",
        "balance": acc.get_balance()
        # "account_info": acc.show_account_info()
    }

# Implementing for making a withdraw

@app.get("/bank-account/withdraw")
def withdraw(amount: float):
    # make a withdrawal
    acc.withdraw(amount)

    return {
        "message": "withdrawal successful",
        "balance": acc.get_balance()
    }


# Implementing for making a Transfer 
@app.get("/bank-account/transfer")
def transfer(amount: float):
    # make a withdrawal
    acc.transfer(amount)

    return {
        "message": "Transfer successful",
        "balance": acc.get_balance()
    }
















# acc1 = Bank_Account(
#     account_number=123455,
#     account_holder="Prince Tsegah",
#     account_type="Checkings",
#     account_year=2010,
#     balance=1000,
# )
# acc2 = Bank_Account(
#     account_number=234567,
#     account_holder="Michael Abalo",
#     account_type="Savings",
#     account_year=2000,
#     balance=700,
# )
# acc3 = Bank_Account(
#     account_number=345678,
#     account_holder="Sunday Nwanyim",
#     account_type="Checkings",
#     account_year=2015,
#     balance=500,
# )

# acc1.show_account_info()

