import mysql.connector
mydb = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="",  
    database="Khushi"
)

mycursor = mydb.cursor()
mycursor.execute("SELECT name,email,mobile FROM users")
rows = mycursor.fetchall()

total = len(rows)

index = 0 

while index < total:
    n = int(input("How many rows you want to show "))
    if n == 0:
        break

    end = index + n

    lst=[]
    for i in rows[index:end]:
        name,email,mobile =i
        dic=dict(Name=name ,Email=email , Mobile=mobile )
        lst.append(dic)
    print(lst)

       

    index = end

    if index >= total:
        break