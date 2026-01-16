import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="college"
)

if connection.is_connected():
    print("Connected successfully!")

connection.close()
