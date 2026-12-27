import sqlite3
import os
import sys
if getattr(sys, 'frozen', False):
    base_dir=os.path.dirname(sys.executable)
else:
    base_dir=os.path.dirname(os.path.abspath(__file__))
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
                        (time,category,item,price))
def get_expenses():
       
       with sqlite3.connect(database_path)as database:
                cursor=database.cursor()
                cursor.execute("SELECT*FROM expenses" )
                rows=cursor.fetchall()
                return rows
def delete_expense(expense_id):
        with sqlite3.connect(database_path)as database:
                cursor=database.cursor()
                cursor.execute("""
                DELETE FROM expenses 
                WHERE id=? 
                """,
                (expense_id,))
def update_expense(expense_id,time,category,item,price):
        with sqlite3.connect(database_path)as database:
                cursor=database.cursor()
                cursor.execute("UPDATE expenses SET time=?,category=?,item=?,price=? WHERE id=?",
                (time,category,item,price,expense_id,))
def filter_expenses(search_text,category_filter):
        with sqlite3.connect(database_path)as database:
                cursor=database.cursor()
                query=("SELECT *FROM expenses WHERE item LIKE?")
                parameters=[f"%{search_text}%"]
                if category_filter!="All":
                        query+="AND category=?"
                        parameters.append(category_filter)
                cursor.execute(query,parameters)
                return cursor.fetchall()
def category_sum():
        with sqlite3.connect(database_path)as database:
                cursor=database.cursor()
                query="SELECT category,SUM(price) FROM expenses GROUP BY category"
                cursor.execute(query)
                return (cursor.fetchall())

def budgets():
        with sqlite3.connect(database_path)as database:
                cursor=database.cursor()
                query=("""
                     CREATE TABLE IF NOT EXISTS budget(
                     category TEXT PRIMARY KEY,
                     limit_budget REAL)
                     """)
                cursor.execute(query)
def enter_budget(category,limit_budget):
        with sqlite3.connect(database_path)as database:
                cursor=database.cursor()
                cursor.execute("INSERT OR REPLACE INTO budget(category,limit_budget) VALUES(?,?)",(category,limit_budget))
def get_budget():
        with sqlite3.connect(database_path) as database:
                cursor=database.cursor()
                cursor.execute("SELECT*FROM budget")                
                rows=cursor.fetchall()
                return rows