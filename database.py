# Bank Database Managemnet 
import mysql.connector as sql

mydb = sql.connect(
    host = 'localhost',
    user = 'root',
    password = '1234',
    database = 'bank'
)

cursor = mydb.cursor()

def db_query(str):
    cursor.execute(str)
    result = cursor.fetchall()
    return result
    
def createcustomertable():
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Customer
    (
        username VARCHAR(20) NOT NULL,
        password VARCHAR(20) NOT NULL,
        name VARCHAR(20) NOT NULL,
        age INTEGER NOT NULL,
        city VARCHAR(20) NOT NULL,
        balance INTEGER NOT NULL,
        account_number INTEGER NOT NULL,
        status BOOLEAN
    )
''')

mydb.commit()

if __name__ == '__main__':
    createcustomertable()

