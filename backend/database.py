# database.py
import mysql.connector
from mysql.connector import Error

def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",          
            password="RAJ@123",         
            database="helphub",
            port=3306
        )
        return conn
    except Error as e:
        print("DB connection error:", e)
        raise
