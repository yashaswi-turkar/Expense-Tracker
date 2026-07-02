import sqlite3
from expense import Expense

connection = sqlite3.connect("expenses.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    description TEXT NOT NULL,
    date TEXT NOT NULL
)
""")
connection.commit()


def save_expense(expense):
    cursor.execute("""
    INSERT INTO expenses(amount, category, description, date)
    VALUES (?, ?, ?, ?)
    """, (expense.amount, expense.category, expense.description, expense.date))
    connection.commit()


def load_expenses():
    cursor.execute("SELECT * FROM expenses ORDER BY id")
    rows = cursor.fetchall()

    expenses = []

    for row in rows:
        expenses.append(
            Expense(row[0], row[1], row[2], row[3], row[4])
        )

    return expenses


def update_expense(expense):
    cursor.execute("""
    UPDATE expenses
    SET amount=?, category=?, description=?, date=?
    WHERE id=?
    """, (
        expense.amount,
        expense.category,
        expense.description,
        expense.date,
        expense.id
    ))
    connection.commit()


def delete_expense(expense_id):
    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    connection.commit()


def search_expenses(category):
    cursor.execute(
        "SELECT * FROM expenses WHERE LOWER(category)=LOWER(?) ORDER BY id",
        (category,)
    )

    rows = cursor.fetchall()

    expenses = []

    for row in rows:
        expenses.append(
            Expense(row[0], row[1], row[2], row[3], row[4])
        )

    return expenses


def get_total_spending():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]
    return total if total else 0


def get_category_summary():
    cursor.execute("""
    SELECT category, SUM(amount)
    FROM expenses
    GROUP BY category
    ORDER BY category
    """)
    return cursor.fetchall()


def get_statistics():

    cursor.execute("""
    SELECT COUNT(*), SUM(amount), MAX(amount), MIN(amount), AVG(amount)
    FROM expenses
    """)
    stats = cursor.fetchone()

    cursor.execute("""
    SELECT TRIM(LOWER(category)), COUNT(*)
    FROM expenses
    GROUP BY TRIM(LOWER(category))
    ORDER BY COUNT(*) DESC
    LIMIT 1
    """)
    result = cursor.fetchone()

    most_used = result[0].title() if result else "N/A"

    return (*stats, most_used)


def close_connection():
    connection.close()