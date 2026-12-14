import sqlite3
import sys
from pathlib import Path


# =====================================
# DATABASE CONFIGURATION
# =====================================

if getattr(sys, "frozen", False):
    DATABASE_PATH = Path(sys.executable).parent / "expenses.db"
else:
    DATABASE_PATH = Path(__file__).parent / "expenses.db"


# =====================================
# DATABASE CONNECTION
# =====================================

def get_connection():

    connection = sqlite3.connect(DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    return connection


# =====================================
# INITIALIZE DATABASE
# =====================================

def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            title TEXT NOT NULL,

            amount REAL NOT NULL,

            category TEXT NOT NULL,

            expense_date TEXT NOT NULL,

            description TEXT DEFAULT '',

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    connection.commit()

    connection.close()


# =====================================
# ADD EXPENSE
# =====================================

def add_expense(title, amount, category, expense_date, description=""):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO expenses
        (title, amount, category, expense_date, description)

        VALUES (?, ?, ?, ?, ?)
    """, (
        title,
        amount,
        category,
        expense_date,
        description
    ))

    connection.commit()

    connection.close()


# =====================================
# GET ALL EXPENSES
# =====================================

def get_all_expenses():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM expenses
        ORDER BY expense_date DESC, id DESC
    """)

    expenses = cursor.fetchall()

    connection.close()

    return expenses


# =====================================
# GET EXPENSE BY ID
# =====================================

def get_expense_by_id(expense_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM expenses
        WHERE id = ?
    """, (expense_id,))

    expense = cursor.fetchone()

    connection.close()

    return expense


# =====================================
# UPDATE EXPENSE
# =====================================

def update_expense(
    expense_id,
    title,
    amount,
    category,
    expense_date,
    description=""
):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE expenses

        SET
            title = ?,
            amount = ?,
            category = ?,
            expense_date = ?,
            description = ?

        WHERE id = ?
    """, (
        title,
        amount,
        category,
        expense_date,
        description,
        expense_id
    ))

    connection.commit()

    connection.close()


# =====================================
# DELETE EXPENSE
# =====================================

def delete_expense(expense_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM expenses
        WHERE id = ?
    """, (expense_id,))

    connection.commit()

    connection.close()


# =====================================
# CALCULATE TOTAL EXPENSES
# =====================================

def get_total_expenses():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT SUM(amount)
        FROM expenses
    """)

    result = cursor.fetchone()[0]

    connection.close()

    return result if result is not None else 0


# =====================================
# GET MONTHLY EXPENSES
# =====================================

def get_monthly_expenses(year, month):

    connection = get_connection()

    cursor = connection.cursor()

    month_string = f"{year}-{month:02d}"

    cursor.execute("""
        SELECT SUM(amount)
        FROM expenses
        WHERE substr(expense_date, 1, 7) = ?
    """, (month_string,))

    result = cursor.fetchone()[0]

    connection.close()

    return result if result is not None else 0


# =====================================
# SEARCH EXPENSES
# =====================================

def search_expenses(keyword):

    connection = get_connection()

    cursor = connection.cursor()

    search_keyword = f"%{keyword}%"

    cursor.execute("""
        SELECT *
        FROM expenses

        WHERE
            title LIKE ?
            OR category LIKE ?
            OR description LIKE ?

        ORDER BY expense_date DESC
    """, (
        search_keyword,
        search_keyword,
        search_keyword
    ))

    results = cursor.fetchall()

    connection.close()

    return results


# =====================================
# GET EXPENSES BY CATEGORY
# =====================================

def get_expenses_by_category():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            category,
            SUM(amount) AS total

        FROM expenses

        GROUP BY category

        ORDER BY total DESC
    """)

    results = cursor.fetchall()

    connection.close()

    return results