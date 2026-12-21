import sqlite3

database_path="C:\Users\Dell\Documents\GitHub\Expense-tracker\expense.db"
database=sqlite3.connect(database_path)
cursor=database.cursor()

cursor.execute()