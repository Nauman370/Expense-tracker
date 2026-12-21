import sqlite3
import os
base_dir = os.path.dirname(os.path.abspath(__file__))
database_path = os.path.join(base_dir, "expense.db")
database=sqlite3.connect(database_path)
cursor=database.cursor()

cursor.execute("""
        CREATE TABLE IF NOT EXISTS  expenses(
        id INTEGER PRIMARY KEY,
        time TEXT,
        category TEXT,
        item TEXT,
        price REAL)
""")
cursor.execute(
                "INSERT INTO expenses (time,category,item,price) VALUES (?,?,?,?)",
                ("21- December-2026","Lesiure","PS5",500))
database.commit()
cursor.execute("SELECT*FROM expenses" )
rows=cursor.fetchall()

for i in rows:
    print (i[1])
    print (i[2])
    print (i[3])
    print (i[4])
database.close()