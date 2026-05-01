# deposit.py

from data import account

def deposit():
    amount = int(input("Enter amount to deposit: "))
    
    account["balance"] += amount
    account["transactions"].append(("Deposited", amount))
    
    print("Deposit successful!")