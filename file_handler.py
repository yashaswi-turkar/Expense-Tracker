from expense import Expense


def save_expense(expense):

    with open("expenses.txt", "a") as file:

        file.write(
            f"{expense.amount},"
            f"{expense.category},"
            f"{expense.description},"
            f"{expense.date}\n"
        )


def load_expenses():

    expenses = []

    try:

        with open("expenses.txt", "r") as file:

            for line in file:

                data = line.strip().split(",")

                if len(data) == 4:

                    expense = Expense(
                        float(data[0]),
                        data[1],
                        data[2],
                        data[3]
                    )

                    expenses.append(expense)

    except FileNotFoundError:

        pass

    return expenses


def save_all_expenses(expenses):

    with open("expenses.txt", "w") as file:

        for expense in expenses:

            file.write(
                f"{expense.amount},"
                f"{expense.category},"
                f"{expense.description},"
                f"{expense.date}\n"
            )