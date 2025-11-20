import pymysql
from db_config import *

def connect():
    return pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )


def register():
    username = input("Enter your  username: ")
    password = input("Enter your  password: ")

    db = connect()
    cursor = db.cursor()

    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", 
                       (username, password))
        db.commit()
        print("Registration done successfully!")
    except:
        print("Username already exists.")
    finally:
        db.close()


def login():
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    db = connect()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", 
                   (username, password))
    user = cursor.fetchone()

    db.close()

    if user:
        print("Login is done successful! \n")
        return True
    else:
        print("Invalid username or password")
        return False