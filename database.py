import sqlite3
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
database_path = os.path.join(base_dir, "expense.db")
def init_db():
        with sqlite3.connect(database_path)as database:
                cursor=database.cursor()
                cursor.execute("""
                        CREATE TABLE IF NOT EXISTS  expenses(
                        id INTEGER PRIMARY KEY,
                        time TEXT,
                        category TEXT,
                        item TEXT,
                        price REAL)
                """)
def add_expense(time,category,item,price):
        with sqlite3.connect(database_path)as database:
                cursor=database.cursor()
                cursor.execute(
                        "INSERT INTO expenses (time,category,item,price) VALUES (?,?,?,?)",
                        ("21- December-2026","Lesiure","PS5",500))
        database.commit()
def get_expenses():
       with sqlite3.connect(database_path)as database:

        cursor=database.cursor()
        cursor.execute("SELECT*FROM expenses" )
        rows=cursor.fetchall()

        for i in rows:
                return (f" Time:{i[1]}|Type:{i[2]}|Thing:{i[3]}|Cost:{i[4]}")