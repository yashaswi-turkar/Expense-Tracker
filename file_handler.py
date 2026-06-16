def save_expense(expense):

    file = open("expenses.txt", "a")

    file.write(
        f"{expense.amount},{expense.category},{expense.description}\n"
    )

    file.close()


def load_expenses():

    expenses = []

    try:

        file = open("expenses.txt", "r")

        for line in file:

            data = line.strip().split(",")

            if len(data) == 3:
                expenses.append(data)

        file.close()

    except FileNotFoundError:

        pass

    return expenses


def save_all_expenses(expenses):

    file = open("expenses.txt", "w")

    for expense in expenses:

        file.write(
            f"{expense[0]},{expense[1]},{expense[2]}\n"
        )

    file.close()