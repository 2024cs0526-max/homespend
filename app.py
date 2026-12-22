import streamlit as st
import csv
import os
import pandas as pd

FILE_NAME = "expenses.csv"

def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Date", "Category", "Amount", "Description"])

def load_expenses():
    return pd.read_csv(FILE_NAME)

def save_expenses(data):
    data.to_csv(FILE_NAME, index=False)

create_file()

st.title("HomeSpend")
st.subheader("Household Expense Tracker")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Expense", "View Expenses", "Total Expenses",
     "Search by Category", "Edit Expense"]
)

if menu == "Add Expense":
    st.header("Add Expense")

    date = st.date_input("Date")
    category = st.selectbox(
        "Category",
        ["Food", "Travel", "Shopping", "Bills", "Education", "Others"]
    )
    amount = st.number_input("Amount", min_value=0.0)
    description = st.text_input("Description")

    if st.button("Add Expense"):
        if amount > 0:
            data = load_expenses()

            if data.empty:
                expense_id = 1
            else:
                expense_id = int(data["ID"].max()) + 1

            new_expense = pd.DataFrame([{
                "ID": expense_id,
                "Date": date.strftime("%d-%m-%Y"),
                "Category": category,
                "Amount": amount,
                "Description": description
            }])

            data = pd.concat([data, new_expense], ignore_index=True)
            save_expenses(data)

            st.success("Expense added successfully!")
        else:
            st.error("Enter a valid amount.")

elif menu == "View Expenses":
    st.header("View Expenses")

    data = load_expenses()

    if data.empty:
        st.info("No expenses found.")
    else:
        st.dataframe(data, use_container_width=True)

elif menu == "Total Expenses":
    st.header("Total Expenses")

    data = load_expenses()

    if data.empty:
        st.info("No expenses found.")
    else:
        total = data["Amount"].sum()
        st.metric("Total Expenses", f"Rs. {total:.2f}")

elif menu == "Search by Category":
    st.header("Search Expenses")

    category = st.selectbox(
        "Select Category",
        ["Food", "Travel", "Shopping", "Bills", "Education", "Others"]
    )

    data = load_expenses()

    if not data.empty:
        result = data[
            data["Category"].str.lower() == category.lower()
        ]

        if not result.empty:
            st.dataframe(result, use_container_width=True)
        else:
            st.warning("No expenses found.")
    else:
        st.info("No expenses found.")

elif menu == "Edit Expense":
    st.header("Edit Expense")

    data = load_expenses()

    if data.empty:
        st.info("No expenses available to edit.")
    else:
        expense_id = st.selectbox(
            "Select Expense ID",
            data["ID"].tolist()
        )

        expense = data[data["ID"] == expense_id].iloc[0]

        with st.form("edit_expense_form"):
            date = st.text_input("Date", str(expense["Date"]))
            category = st.text_input("Category", str(expense["Category"]))
            amount = st.number_input(
                "Amount",
                min_value=0.0,
                value=float(expense["Amount"])
            )
            description = st.text_input(
                "Description",
                str(expense["Description"])
            )

            update = st.form_submit_button("Update Expense")

            if update:
                if amount > 0:
                    data.loc[data["ID"] == expense_id, "Date"] = date
                    data.loc[data["ID"] == expense_id, "Category"] = category
                    data.loc[data["ID"] == expense_id, "Amount"] = amount
                    data.loc[data["ID"] == expense_id, "Description"] = description

                    save_expenses(data)

                    st.success("Expense updated successfully!")
                else:
                    st.error("Enter a valid amount.")

st.sidebar.write("HomeSpend Project")