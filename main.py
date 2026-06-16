from expense import Expense
from file_handler import (
    save_expense,
    load_expenses,
    save_all_expenses
)

expenses = load_expenses()

while True:

    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Edit Expense")
    print("5. Category Summary")
    print("6. Total Spending")
    print("7. Search Expenses")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        try:

            amount = float(
                input("Enter amount: ")
            )

        except ValueError:

            print(
                "Invalid amount! Please enter a number."
            )

            continue

        category = input(
            "Enter category: "
        )

        description = input(
            "Enter description: "
        )

        expense = Expense(
            amount,
            category,
            description
        )

        expenses.append(
            [str(amount), category, description]
        )

        save_expense(expense)

        print(
            "Expense Added Successfully!"
        )

    elif choice == "2":

        if len(expenses) == 0:

            print("\nNo expenses found.")

        else:

            print("\nAll Expenses:")

            for i, expense in enumerate(
                expenses,
                start=1
            ):

                print(f"\nExpense #{i}")
                print(f"Amount: {expense[0]}")
                print(f"Category: {expense[1]}")
                print(f"Description: {expense[2]}")
                print("-------------------")

    elif choice == "3":

        if len(expenses) == 0:

            print("\nNo expenses to delete.")

        else:

            expense_number = int(
                input(
                    "Enter expense number to delete: "
                )
            )

            if 1 <= expense_number <= len(expenses):

                expenses.pop(
                    expense_number - 1
                )

                save_all_expenses(
                    expenses
                )

                print(
                    "Expense deleted permanently!"
                )

            else:

                print(
                    "Invalid expense number!"
                )

    elif choice == "4":

        if len(expenses) == 0:

            print(
                "\nNo expenses to edit."
            )

        else:

            expense_number = int(
                input(
                    "Enter expense number to edit: "
                )
            )

            if 1 <= expense_number <= len(expenses):

                new_amount = input(
                    "Enter new amount: "
                )

                new_category = input(
                    "Enter new category: "
                )

                new_description = input(
                    "Enter new description: "
                )

                expenses[
                    expense_number - 1
                ] = [
                    new_amount,
                    new_category,
                    new_description
                ]

                save_all_expenses(
                    expenses
                )

                print(
                    "Expense updated successfully!"
                )

            else:

                print(
                    "Invalid expense number!"
                )

    elif choice == "5":

        category_totals = {}

        for expense in expenses:

            category = expense[1]
            amount = float(
                expense[0]
            )

            if category in category_totals:

                category_totals[
                    category
                ] += amount

            else:

                category_totals[
                    category
                ] = amount

        print(
            "\nCategory Summary:"
        )

        for category, total in (
            category_totals.items()
        ):

            print(
                f"{category}: {total}"
            )

    elif choice == "6":

        total = 0

        for expense in expenses:

            total += float(
                expense[0]
            )

        print(
            f"\nTotal Spending: {total}"
        )

    elif choice == "7":

        search_category = input(
            "Enter category to search: "
        )

        print(
            "\nMatching Expenses:"
        )

        found = False

        for expense in expenses:

            if (
                expense[1].lower()
                == search_category.lower()
            ):

                print(
                    f"{expense[0]} | "
                    f"{expense[1]} | "
                    f"{expense[2]}"
                )

                found = True

        if found == False:

            print(
                "No expenses found."
            )

    elif choice == "8":

        print("Goodbye!")
        break

    else:

        print(
            "Invalid Choice!"
        )