import re
import mysql.connector
from mysql.connector import Error

def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if mobile.isdigit() and len(mobile)==10:
        return True
    else:
        return False

def is_valid_phone(mobile):
    return mobile.isdigit() and len(mobile) == 10

name = input("Enter your name: ")
email = input("Enter your email: ")
mobile = input("Enter your phone number: ")

if not is_valid_email(email):
    print("Invalid email format. Please try again.")
elif not is_valid_phone(mobile):
    print("Invalid phone number. It should be 10 digits.")
else:
    try:
        connection = mysql.connector.connect(
            host='127.0.0.1',
            user='root',
            password='', 
            database='Khushi'
        )

        if connection.is_connected():
            cursor = connection.cursor()

            query = "INSERT INTO users (name, email, mobile) VALUES (%s, %s, %s)"
            values = (name, email, mobile)
            cursor.execute(query, values)
            connection.commit()

            print("Data saved successfully!")

    except Error as e:
        print(f"Error: {e}")



















