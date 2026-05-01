# transaction_history.py

from data import account

def show_transactions():
    print("\nTransaction History:")
    
    if not account["transactions"]:
        print("No transactions yet.")
    else:
        for t in account["transactions"]:
            print("-", t)