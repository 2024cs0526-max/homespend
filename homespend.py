import csv
import os

FILE_NAME = "expenses.csv"

def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Date", "Category", "Amount", "Description"])

def add_expense():
    expense_id = 1

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

        if len(rows) > 1:
            expense_id = max(int(row[0]) for row in rows[1:]) + 1

    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([expense_id, date, category, amount, description])

    print("Expense added successfully!")

def view_expenses():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

        if len(rows) <= 1:
            print("No expenses found.")
        else:
            for row in rows:
                print(row)

def total_expenses():
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total = total + float(row["Amount"])

    print("Total Expenses: Rs.", total)

def search_category():
    category = input("Enter category to search: ").lower()
    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Category"].lower() == category:
                print(row)
                found = True

    if not found:
        print("No expenses found.")

def edit_expense():
    view_expenses()

    expense_id = input("Enter Expense ID to edit: ")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    found = False

    for row in rows[1:]:
        if row[0] == expense_id:
            found = True

            print("Enter new details:")
            row[1] = input("Enter new date (DD-MM-YYYY): ")
            row[2] = input("Enter new category: ")
            row[3] = float(input("Enter new amount: "))
            row[4] = input("Enter new description: ")

            print("Expense updated successfully!")
            break

    if not found:
        print("Expense ID not found.")
        return

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

create_file()

while True:
    print("\n========== HOMESPEND ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Search by Category")
    print("5. Edit Expense")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        search_category()
    elif choice == "5":
        edit_expense()
    elif choice == "6":
        print("Thank you for using HomeSpend!")
        break
    else:
        print("Invalid choice!")