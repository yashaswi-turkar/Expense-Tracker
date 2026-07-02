from datetime import datetime

from expense import Expense
from file_handler import (
    save_expense,
    load_expenses,
    update_expense,
    delete_expense,
    search_expenses,
    get_total_spending,
    get_category_summary,
    get_statistics,
    close_connection
)

while True:

    print("\n========== Expense Tracker ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Edit Expense")
    print("5. Category Summary")
    print("6. Total Spending")
    print("7. Search Expense")
    print("8. Statistics Dashboard")
    print("9. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        try:
            amount = float(input("Enter amount: "))
        except ValueError:
            print("Invalid amount!")
            continue

        category = input("Enter category: ")
        description = input("Enter description: ")

        expense = Expense(
            None,
            amount,
            category,
            description,
            datetime.now().strftime("%d-%m-%Y")
        )

        save_expense(expense)

        print("\nExpense added successfully!")

    elif choice == "2":

        expenses = load_expenses()

        if not expenses:
            print("\nNo expenses found.")
            continue

        print("\n========== All Expenses ==========\n")

        for expense in expenses:

            print(f"ID          : {expense.id}")
            print(f"Amount      : ₹{expense.amount}")
            print(f"Category    : {expense.category}")
            print(f"Description : {expense.description}")
            print(f"Date        : {expense.date}")
            print("-" * 35)

    elif choice == "3":

        expense_id = int(input("Enter Expense ID: "))

        delete_expense(expense_id)

        print("\nExpense deleted successfully!")

    elif choice == "4":

        expense_id = int(input("Enter Expense ID: "))

        expenses = load_expenses()

        expense = next(
            (e for e in expenses if e.id == expense_id),
            None
        )

        if expense is None:

            print("Expense not found.")
            continue

        try:
            expense.amount = float(
                input("Enter new amount: ")
            )
        except ValueError:
            print("Invalid amount!")
            continue

        expense.category = input("Enter new category: ")
        expense.description = input("Enter new description: ")
        expense.date = input("Enter new date (DD-MM-YYYY): ")

        update_expense(expense)

        print("\nExpense updated successfully!")

    elif choice == "5":

        summary = get_category_summary()

        if not summary:
            print("\nNo expenses found.")
        else:
            print("\n====== Category Summary ======\n")

            for category, total in summary:
                print(f"{category:<15} ₹{total}")

    elif choice == "6":

        total = get_total_spending()

        print(f"\nTotal Spending : ₹{total}")


    elif choice == "7":

        category = input("Enter category to search: ")

        expenses = search_expenses(category)

        if not expenses:

            print("\nNo expenses found.")

        else:

            print("\n====== Search Results ======\n")

            for expense in expenses:

                print(f"ID          : {expense.id}")
                print(f"Amount      : ₹{expense.amount}")
                print(f"Category    : {expense.category}")
                print(f"Description : {expense.description}")
                print(f"Date        : {expense.date}")
                print("-" * 35)


    elif choice == "8":

        expenses = load_expenses()

        if not expenses:

            print("\nNo expenses found.")

        else:

            count, total, highest, lowest, average, most_used = get_statistics()

            print("\n====== Statistics Dashboard ======\n")

            print(f"Total Expenses     : {count}")
            print(f"Total Spending     : ₹{total}")
            print(f"Highest Expense    : ₹{highest}")
            print(f"Lowest Expense     : ₹{lowest}")
            print(f"Average Expense    : ₹{average:.2f}")
            print(f"Most Used Category : {most_used}")

            print("\n==================================")


    elif choice == "9":

        close_connection()

        print("\nThank you for using Expense Tracker ")
        break


    else:

        print("\nInvalid Choice!")