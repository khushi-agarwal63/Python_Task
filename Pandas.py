import mysql.connector
import streamlit as st
import os
import pandas as pd
from dotenv import load_dotenv
load_dotenv()

connection = mysql.connector.connect(
    host=os.getenv('DB_HOST'),
    database=os.getenv('DB_DATABASE'),
    user=os.getenv('DB_USER'),
    password=os.getenv('DB_PASSWORD'),
)
table=os.getenv('DB_TABLE')

mycursor=connection.cursor(dictionary=True)
if mycursor:
    mycursor.execute("SELECT * from users")
    rows=mycursor.fetchall() 

    df=pd.DataFrame(rows)
    st.dataframe(df,hide_index=True)