from datetime import datetime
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
    print("8. Statistics Dashboard")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        try:
            amount = float(input("Enter amount: "))

        except ValueError:
            print("Invalid amount! Please enter a number.")
            continue

        category = input("Enter category: ")
        description = input("Enter description: ")

        date = datetime.now().strftime("%d-%m-%Y")

        expense = Expense(
            amount,
            category,
            description,
            date
        )

        expenses.append(expense)

        save_expense(expense)

        print("Expense Added Successfully!")

    elif choice == "2":

        if len(expenses) == 0:

            print("\nNo expenses found.")

        else:

            print("\nAll Expenses:")

            for i, expense in enumerate(expenses, start=1):

                print(f"\nExpense #{i}")
                print(f"Amount: {expense.amount}")
                print(f"Category: {expense.category}")
                print(f"Description: {expense.description}")
                print(f"Date: {expense.date}")
                print("-------------------------")

    elif choice == "3":

        if len(expenses) == 0:

            print("\nNo expenses to delete.")

        else:

            expense_number = int(
                input("Enter expense number to delete: ")
            )

            if 1 <= expense_number <= len(expenses):

                expenses.pop(expense_number - 1)

                save_all_expenses(expenses)

                print("Expense deleted permanently!")

            else:

                print("Invalid expense number!")

    elif choice == "4":

        if len(expenses) == 0:

            print("\nNo expenses to edit.")

        else:

            expense_number = int(
                input("Enter expense number to edit: ")
            )

            if 1 <= expense_number <= len(expenses):

                expense = expenses[expense_number - 1]

                try:
                    expense.amount = float(
                        input("Enter new amount: ")
                    )

                except ValueError:
                    print("Invalid amount!")
                    continue

                expense.category = input(
                    "Enter new category: "
                )

                expense.description = input(
                    "Enter new description: "
                )

                expense.date = input(
                    "Enter new date (DD-MM-YYYY): "
                )

                save_all_expenses(expenses)

                print("Expense updated successfully!")

            else:

                print("Invalid expense number!")

    elif choice == "5":

        category_totals = {}

        for expense in expenses:

            if expense.category in category_totals:

                category_totals[
                    expense.category
                ] += expense.amount

            else:

                category_totals[
                    expense.category
                ] = expense.amount

        print("\nCategory Summary:")

        for category, total in category_totals.items():

            print(f"{category}: ₹{total}")

    elif choice == "6":

        total = 0

        for expense in expenses:

            total += expense.amount

        print(f"\nTotal Spending: ₹{total}")

    elif choice == "7":

        search_category = input(
            "Enter category to search: "
        )

        print("\nMatching Expenses:")

        found = False

        for expense in expenses:

            if expense.category.lower() == search_category.lower():

                print(
                    f"{expense.amount} | "
                    f"{expense.category} | "
                    f"{expense.description} | "
                    f"{expense.date}"
                )

                found = True

        if not found:

            print("No expenses found.")

    elif choice == "8":
        if len(expenses) == 0:
          print("\nNo expenses found.")
        else:
           print("\n========== Expense Statistics ==========\n")
 
           print(f"Total Expenses      : {len(expenses)}")

           total = 0
           for expense in expenses:
              total += expense.amount
           print(f"Total Spending      : ₹{total}")

           highest = expenses[0].amount
           for expense in expenses:
               if expense.amount > highest:
                highest = expense.amount
           print(f"Highest Expense     : ₹{highest}")

           lowest = expenses[0].amount
           for expense in expenses:
             if expense.amount < lowest:
                lowest = expense.amount
           print(f"Lowest Expense      : ₹{lowest}")

           average = total / len(expenses)
           print(f"Average Expense     : ₹{average:.2f}")

           category_count = {}
           for expense in expenses:
             if expense.category in category_count:
                category_count[expense.category] += 1
             else:
                category_count[expense.category] = 1

           most_used_category = max(category_count, key=category_count.get)
           print(f"Most Used Category  : {most_used_category}")

           print("\n========================================")
    elif choice == "9":

        print("Goodbye!")
        break

    else:

        print("Invalid Choice!")