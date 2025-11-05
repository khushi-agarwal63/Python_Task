import mysql.connector
# import pyscopg2


connection = mysql.connector.connect(host='127.0.0.1', user='root',database='Khushi')
print(connection.is_connected())

cursor = connection.cursor()

query_to_execute= "SELECT * FROM users;"
cursor.execute(query_to_execute)
data=cursor.fetchall()  
print(data)
