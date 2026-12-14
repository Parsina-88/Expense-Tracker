from datetime import datetime

import database


# =====================================
# EXPENSE CATEGORIES
# =====================================

CATEGORIES = [
    "Food",
    "Transportation",
    "Shopping",
    "Entertainment",
    "Health",
    "Education",
    "Bills",
    "Travel",
    "Other"
]


# =====================================
# VALIDATE EXPENSE DATA
# =====================================

def validate_expense(title, amount, category, expense_date):

    if not title or not title.strip():
        raise ValueError("Please enter an expense title.")

    try:
        amount = float(amount)
    except (ValueError, TypeError):
        raise ValueError("Please enter a valid amount.")

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    if category not in CATEGORIES:
        raise ValueError("Please select a valid category.")

    try:
        datetime.strptime(expense_date, "%Y-%m-%d")
    except (ValueError, TypeError):
        raise ValueError("Date must use YYYY-MM-DD format.")

    return True


# =====================================
# ADD NEW EXPENSE
# =====================================

def create_expense(title, amount, category, expense_date, description=""):

    validate_expense(
        title,
        amount,
        category,
        expense_date
    )

    database.add_expense(
        title.strip(),
        float(amount),
        category,
        expense_date,
        description.strip()
    )


# =====================================
# GET ALL EXPENSES
# =====================================

def get_expenses():

    return database.get_all_expenses()


# =====================================
# GET SINGLE EXPENSE
# =====================================

def get_expense(expense_id):

    return database.get_expense_by_id(expense_id)


# =====================================
# UPDATE EXPENSE
# =====================================

def edit_expense(
    expense_id,
    title,
    amount,
    category,
    expense_date,
    description=""
):

    validate_expense(
        title,
        amount,
        category,
        expense_date
    )

    existing_expense = database.get_expense_by_id(expense_id)

    if existing_expense is None:
        raise ValueError("Expense not found.")

    database.update_expense(
        expense_id,
        title.strip(),
        float(amount),
        category,
        expense_date,
        description.strip()
    )


# =====================================
# DELETE EXPENSE
# =====================================

def remove_expense(expense_id):

    existing_expense = database.get_expense_by_id(expense_id)

    if existing_expense is None:
        raise ValueError("Expense not found.")

    database.delete_expense(expense_id)


# =====================================
# SEARCH EXPENSES
# =====================================

def search_expenses(keyword):

    return database.search_expenses(keyword.strip())


# =====================================
# CALCULATE TOTAL EXPENSES
# =====================================

def calculate_total():

    return database.get_total_expenses()


# =====================================
# GET MONTHLY REPORT
# =====================================

def monthly_report(year, month):

    if not 1 <= int(month) <= 12:
        raise ValueError("Month must be between 1 and 12.")

    return database.get_monthly_expenses(
        int(year),
        int(month)
    )


# =====================================
# GET CATEGORY REPORT
# =====================================

def category_report():

    return database.get_expenses_by_category()