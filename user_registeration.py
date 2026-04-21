# User Registeration SignUp and SignIn

from database import *
from customer import customer
from bank import Bank
import random


#Registeration Form SignUp()

def signUp():
    username = input("Create Username ")
    
    temp = db_query(f"SELECT username FROM Customer WHERE username = '{username}'")
    if temp:
        print("Already Exists Use Different")
        signUp()
    else:
        print("Username Available Please Proceed...")
        password = input("Enter password ")
        name = input("Enter Name ")
        age = int(input("Enter Age "))
        city = input("Enter City Name ")
        
        while True:
            account_number = int(random.randint(10000000,99999999))
            temp = db_query(f"SELECT account_number FROM Customer WHERE account_number = '{account_number}'")
            if temp:
                continue
            else:
                print(f"Account Number is : {account_number}")
                break
        
        status = True
        
        cust = customer(username, password, name, age, city,status, account_number)
        cust.createuser()
        print("User registered successfully!")
        
        bobj=Bank(username,account_number)
        bobj.create_transaction_table()
 

# Login Form SignIn()

def signIn():
    username = input("Enter Username ")
    temp = db_query(f"SELECT username FROM Customer WHERE username = '{username}';")
    if temp:
        while True:
            password = input(f"Welcome {username} Enter Password ")
            temp = db_query(f"SELECT password FROM Customer WHERE password = '{password}';")
            if temp:
                 print(f"{username} Login Sucessfully ")
                 break
            else:
                print("Wrong Password Try Again..")
                continue
        return username
    else:
        print("Enter Different Username")
        signIn()



        


    
        