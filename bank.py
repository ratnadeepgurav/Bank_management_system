# Bank Services
from database import *

class Bank:
    def __init__(self,username,account_number):
        self.__username = username
        self.__account_number = account_number

    def create_transaction_table(self):
        cursor.execute(f"CREATE TABLE IF NOT EXISTS {self.__username}_transaction ("
                       f"timedate VARCHAR(30), account_number INTEGER, remarks VARCHAR(30), amount INTEGER)")
        mydb.commit()

    def deposit(self, amount):
        cursor.execute(f"UPDATE Customer SET balance = balance + %s WHERE username = %s", (amount, self.__username))
        mydb.commit()
        from datetime import datetime
        timedate = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute(f"INSERT INTO {self.__username}_transaction (timedate, account_number, remarks, amount) VALUES (%s, %s, %s, %s)", 
                       (timedate, self.__account_number, 'Deposited', amount))
        mydb.commit()
        print(f"Deposited {amount}. New balance updated.")

    def balance_enquiry(self):
        result = db_query(f"SELECT balance FROM Customer WHERE username = '{self.__username}'")
        if result:
            print(f"Current balance: {result[0][0]}")
        else:
            print("No balance found.")

    def withdraw(self, amount):
        balance_result = db_query(f"SELECT balance FROM Customer WHERE username = '{self.__username}'")
        if not balance_result:
            print("Account not found.")
            return
        balance = balance_result[0][0]
        if amount > balance:
            print("Insufficient balance.")
            return
        cursor.execute(f"UPDATE Customer SET balance = balance - %s WHERE username = %s", (amount, self.__username))
        mydb.commit()
        from datetime import datetime
        timedate = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute(f"INSERT INTO {self.__username}_transaction (timedate, account_number, remarks, amount) VALUES (%s, %s, %s, %s)", 
                       (timedate, self.__account_number, 'Withdrawn', -amount))
        mydb.commit()
        print(f"Withdrew {amount}. New balance: {balance - amount}")

    def fund_transfer(self, target_account, amount):
        self_balance = db_query(f"SELECT balance FROM Customer WHERE account_number = {self.__account_number}")[0][0]
        if amount > self_balance:
            print("Insufficient balance for transfer.")
            return
        target_result = db_query(f"SELECT username FROM Customer WHERE account_number = {target_account}")
        if not target_result:
            print("Target account not found.")
            return
        cursor.execute(f"UPDATE Customer SET balance = balance - %s WHERE account_number = %s", (amount, self.__account_number))
        cursor.execute(f"UPDATE Customer SET balance = balance + %s WHERE account_number = %s", (amount, target_account))
        mydb.commit()
        from datetime import datetime
        timedate = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute(f"INSERT INTO {self.__username}_transaction (timedate, account_number, remarks, amount) VALUES (%s, %s, %s, %s)", 
                       (timedate, self.__account_number, f'Transfer to {target_account}', -amount))
        mydb.commit()
        print(f"Transferred {amount} to account {target_account}.")
