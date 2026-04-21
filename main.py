# Bank Management System - Professional Banking App
# Imports 
from user_registeration import signUp, signIn
from bank import Bank
from database import createcustomertable, db_query

# Initialize database
createcustomertable()

status = False
print("===== Welcome to RG Banking System =====")

# Registration/Login loop
while True:
    try:
        register = int(input('\n1. SignUp\n2. SignIn\nEnter choice: '))
        if register == 1:
            signUp()
        elif register == 2:
            username = signIn()
            status = True
            break
        else:
            print("Invalid option. Enter 1 or 2.")
    except ValueError:
        print("Invalid input. Enter a number.")

# Banking session
if status:
    account_list = db_query(f"SELECT account_number FROM Customer WHERE username = '{username}'")
    account_number = int(account_list[0][0])
    print(f"\nLogged in as {username}, Account: {account_number}")
    
    bobj = Bank(username, account_number)
    
    while status:
        try:
            print("\n--- Banking Menu ---")
            print("1. Balance Enquiry")
            print("2. Cash Deposit")
            print("3. Cash Withdraw")
            print("4. Fund Transfer")
            print("5. Exit")
            facility = int(input("Enter choice: "))
            
            if facility == 1:
                bobj.balance_enquiry()
            elif facility == 2:
                try:
                    amount = int(input("Enter deposit amount: "))
                    if amount <= 0:
                        print("Amount must be positive.")
                        continue
                    bobj.deposit(amount)
                except ValueError:
                    print("Invalid amount.")
            elif facility == 3:
                try:
                    amount = int(input("Enter withdraw amount: "))
                    if amount <= 0:
                        print("Amount must be positive.")
                        continue
                    bobj.withdraw(amount)
                except ValueError:
                    print("Invalid amount.")
            elif facility == 4:
                try:
                    target = int(input("Enter target account number: "))
                    amount = int(input("Enter transfer amount: "))
                    if amount <= 0:
                        print("Amount must be positive.")
                        continue
                    bobj.fund_transfer(target, amount)
                except ValueError:
                    print("Invalid input.")
            elif facility == 5:
                print("Thank you for using RG Bank!")
                status = False
            else:
                print("Invalid choice. Try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")
        except Exception as e:
            print(f"Operation failed: {e}")

