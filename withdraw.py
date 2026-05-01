# withdraw.py

from data import account

def withdraw():
    amount = int(input("Enter amount to withdraw: "))
    
    if amount > account["balance"]:
        print("Insufficient balance!")
    else:
        account["balance"] -= amount
        account["transactions"].append(("Withdrew", amount))
        print("Withdrawal successful!")