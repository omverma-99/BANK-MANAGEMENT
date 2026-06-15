import streamlit as st
import json
import random
import string
from pathlib import Path


class Bank:
    database = "database.json"
    data = []

    if Path(database).exists():
        with open(database, "r") as fs:
            data = json.load(fs)

    @classmethod
    def update(cls):
        with open(cls.database, "w") as fs:
            json.dump(cls.data, fs, indent=4)

    @classmethod
    def account_generate(cls):
        alpha = random.choices(string.ascii_letters, k=8)
        num = random.choices(string.digits, k=4)

        acc = alpha + num
        random.shuffle(acc)

        return "".join(acc)

    @classmethod
    def find_user(cls, accno, pin):
        for user in cls.data:
            if user["AccountNo."] == accno and user["pin"] == pin:
                return user
        return None


bank = Bank()

st.title("🏦 Bank Management System")

menu = st.sidebar.selectbox(
    "Select Option",
    [
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Show Details",
        "Update Details",
        "Delete Account"
    ]
)

# ---------------- CREATE ACCOUNT ----------------
if menu == "Create Account":

    st.header("Create Account")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=0)
    email = st.text_input("Email")
    pin = st.text_input("4 Digit PIN")

    if st.button("Create"):

        if age < 12 or len(pin) != 4:
            st.error("Account cannot be created")
        else:
            info = {
                "name": name,
                "age": age,
                "email": email,
                "AccountNo.": Bank.account_generate(),
                "pin": int(pin),
                "balance": 0
            }

            Bank.data.append(info)
            Bank.update()

            st.success("Account Created Successfully")
            st.write("Account Number:", info["AccountNo."])


# ---------------- DEPOSIT ----------------
elif menu == "Deposit Money":

    st.header("Deposit Money")

    accno = st.text_input("Account Number")
    pin = st.text_input("PIN")
    amount = st.number_input("Amount", min_value=0)

    if st.button("Deposit"):

        user = Bank.find_user(accno, int(pin))

        if user:
            user["balance"] += amount
            Bank.update()
            st.success("Money Deposited Successfully")
        else:
            st.error("User Not Found")


# ---------------- WITHDRAW ----------------
elif menu == "Withdraw Money":

    st.header("Withdraw Money")

    accno = st.text_input("Account Number")
    pin = st.text_input("PIN")
    amount = st.number_input("Amount", min_value=0)

    if st.button("Withdraw"):

        user = Bank.find_user(accno, int(pin))

        if user:

            if amount > user["balance"]:
                st.error("Insufficient Balance")
            else:
                user["balance"] -= amount
                Bank.update()
                st.success("Money Withdrawn Successfully")

        else:
            st.error("User Not Found")


# ---------------- SHOW DETAILS ----------------
elif menu == "Show Details":

    st.header("Show User Details")

    accno = st.text_input("Account Number")
    pin = st.text_input("PIN")

    if st.button("Show"):

        user = Bank.find_user(accno, int(pin))

        if user:
            st.json(user)
        else:
            st.error("No User Found")


# ---------------- UPDATE DETAILS ----------------
elif menu == "Update Details":

    st.header("Update Details")

    accno = st.text_input("Account Number")
    pin = st.text_input("Current PIN")

    new_name = st.text_input("New Name")
    new_email = st.text_input("New Email")
    new_pin = st.text_input("New PIN")

    if st.button("Update"):

        user = Bank.find_user(accno, int(pin))

        if user:

            if new_name:
                user["name"] = new_name

            if new_email:
                user["email"] = new_email

            if new_pin:
                user["pin"] = int(new_pin)

            Bank.update()

            st.success("Details Updated Successfully")

        else:
            st.error("User Not Found")


# ---------------- DELETE ACCOUNT ----------------
elif menu == "Delete Account":

    st.header("Delete Account")

    accno = st.text_input("Account Number")
    pin = st.text_input("PIN")

    if st.button("Delete"):

        user = Bank.find_user(accno, int(pin))

        if user:
            Bank.data.remove(user)
            Bank.update()
            st.success("Account Deleted Successfully")
        else:
            st.error("User Not Found")