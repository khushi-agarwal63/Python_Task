import mysql.connector
import streamlit as st
import os
from dotenv import load_dotenv
import pandas as pd
load_dotenv()

connection = mysql.connector.connect(
    host=os.getenv('DB_HOST'),
    database=os.getenv('DB_DATABASE'),
    user=os.getenv('DB_USER'),
    password=os.getenv('DB_PASSWORD'),
)
table=os.getenv('DB_TABLE')
cursor = connection.cursor(dictionary=True)

name = st.text_input("Enter your name")
email = st.text_input("Enter your email")
mobile = st.text_input("Enter your mobile no.")
submit = st.button("Submit")
           
if submit:
    if not (5 <= len(name) <= 20):
        st.error("Please enter a valid name (only alphabets, 5–20 chars).")

    elif not (13 <= len(email) <= 30 and email.endswith('@gmail.com')):
        st.error("Please enter a valid Gmail address (13–30 chars).")

    elif not (mobile.isdigit() and len(mobile) == 10):
        st.error("Please enter a valid 10-digit mobile number.")

    else:
        query = f"INSERT INTO {table} (name, email, mobile) VALUES (%s, %s, %s)"
        cursor.execute(query, (name, email, mobile))
        connection.commit()
        st.success(f"Record inserted successfully")

        cursor.execute(f"SELECT name , email , mobile FROM {table}")
        rows = cursor.fetchall()
        df = pd.DataFrame(rows)
        st.dataframe(df, hide_index=True)





