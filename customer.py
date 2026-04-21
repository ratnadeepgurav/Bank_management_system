# Customer Details
from database import *

class customer:
    def __init__(self,username,password,name,age,city,status,account_number):
        self.__username = username
        self.__password = password
        self.__name = name
        self.__age = age
        self.__city = city
        self.__status = status
        self.__account_number = account_number

    def createuser(self):
        query = """INSERT INTO Customer (username, password, name, age, city, balance, account_number, status) 
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
        params = (self.__username, self.__password, self.__name, self.__age, self.__city, 0, self.__account_number, self.__status)
        cursor.execute(query, params)
        mydb.commit()
