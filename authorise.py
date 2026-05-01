import data 
print(data.__file__)

from data import account

def welcome():
    attempts = 3
    
    while attempts > 0:
        enter = input("Enter your PIN: ")
        
        if enter == account["pin"]:
            print("\nLogin successful!")
            return True
        else:
            attempts -= 1
            print( "Wrong PIN! Attempts left:", attempts)
                  
    print("Too many failed attempts. Card blocked!")
    return False