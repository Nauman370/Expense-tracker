import sqlite3

database_path=(r"C:\Users\Dell\Documents\GitHub\Expense-tracker\expense.db")
database=sqlite3.connect(database_path)
cursor=database.cursor()

cursor.execute("""
        CREATE TABLE expenses(
        id INTEGER PRIMARY KEY,
        time TEXT,
        category TEXT,
        item TEXT,
        price REAL)
""")
cursor.execute("""
        "INSERT INTO expenses (time,category) VALUES (?,?)"
        ("21- December-2026","Lesiure")
""")
database.commit()
rows=cursor.fetchall()

for i in rows:
    print (i)[1]
    print (i)[2]
database.close()