# main.py
from authorise import welcome
from displaybal import  displaybal
from deposit import deposit

from withdraw import withdraw
from transaction import show_transactions

def main():

    
    while True:
        print("\n...... ATM MENU .....")
        print("1. Display Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transaction History")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            displaybal()
        elif choice == 2:
            deposit()
        elif choice == 3:
            withdraw()
        elif choice == 4:
            show_transactions()
        elif choice == 5:
            print("Thank you for using ATM!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()