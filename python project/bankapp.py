import json
import random
import string
from pathlib import Path
 
import streamlit as st
 
DATA_FILE = Path("data.json")
MAX_DEPOSIT = 10000
 
st.set_page_config(page_title="Bank", page_icon="🏦", layout="centered")
 
st.markdown(
    """
    <style>
      .block-container { max-width: 760px; padding-top: 2rem; }
      .acct-card {
        border: 1px solid rgba(128,128,128,.35);
        border-radius: 10px;
        padding: 1.1rem 1.3rem;
        margin-bottom: 1rem;
      }
      .acct-card .label { font-size: .85rem; opacity: .65; margin: 0; }
      .acct-card .balance { font-size: 2.2rem; font-weight: 600; margin: 0 0 .4rem 0; }
      .acct-card .acct-no { font-family: monospace; font-size: 1.05rem; margin: 0; }
    </style>
    """,
    unsafe_allow_html=True,
)
 
 
# ---------------------------------------------------------------- data layer
class Bank:
    @staticmethod
    def load() -> list:
        try:
            return json.loads(DATA_FILE.read_text())
        except (FileNotFoundError, json.JSONDecodeError):
            return []
 
    @staticmethod
    def save(data: list) -> None:
        DATA_FILE.write_text(json.dumps(data, indent=2))
 
    @staticmethod
    def generate_account_no(existing: set) -> str:
        while True:
            digits = random.choices(string.digits, k=3)
            alpha = random.choices(string.ascii_letters, k=2)
            special = random.choices("!@#$%^&*()", k=2)
            acc_id = digits + alpha + special
            random.shuffle(acc_id)
            acc_id = "".join(acc_id)
            if acc_id not in existing:
                return acc_id
 
    @staticmethod
    def find(data: list, account_no: str, pin: str):
        for user in data:
            if str(user["accountNo"]) == account_no.strip() and str(user["pin"]) == pin.strip():
                return user
        return None
 
 
# ------------------------------------------------------------------- helpers
def login_fields(key: str):
    c1, c2 = st.columns(2)
    account_no = c1.text_input("Account number", key=f"{key}_acc")
    pin = c2.text_input("4-digit PIN", type="password", max_chars=4, key=f"{key}_pin")
    return account_no, pin
 
 
def authenticate(data, account_no, pin):
    if not account_no or not pin:
        st.warning("Enter your account number and PIN.")
        return None
    user = Bank.find(data, account_no, pin)
    if user is None:
        st.error("No account matches that account number and PIN.")
    return user
 
 
def balance_card(user):
    st.markdown(
        f"""
        <div class="acct-card">
          <p class="label">Balance</p>
          <p class="balance">₹{user['balance']:,}</p>
          <p class="acct-no">{user['accountNo']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
 
 
# --------------------------------------------------------------------- pages
def page_create(data):
    st.subheader("Open an account")
    with st.form("create_form"):
        name = st.text_input("Full name")
        c1, c2 = st.columns(2)
        age = c1.number_input("Age", min_value=0, max_value=120, value=18, step=1)
        contact = c2.text_input("Contact number")
        email = st.text_input("Email")
        pin = st.text_input("Choose a 4-digit PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Open account", type="primary")
 
    if not submitted:
        return
 
    if not name.strip() or not contact.strip() or not email.strip():
        st.error("Fill in your name, contact number and email.")
    elif not contact.strip().isdigit():
        st.error("Contact number must contain digits only.")
    elif age < 18:
        st.error("You must be at least 18 to open an account.")
    elif not (pin.isdigit() and len(pin) == 4):
        st.error("PIN must be exactly 4 digits.")
    else:
        account_no = Bank.generate_account_no({str(u["accountNo"]) for u in data})
        info = {
            "name": name.strip(),
            "age": int(age),
            "contact": contact.strip(),
            "email": email.strip(),
            "pin": int(pin),
            "accountNo": account_no,
            "balance": 0,
        }
        data.append(info)
        Bank.save(data)
        st.success("Account opened. Save your account number, you need it to sign in.")
        st.code(account_no, language=None)
 
 
def page_deposit(data):
    st.subheader("Deposit money")
    account_no, pin = login_fields("dep")
    amount = st.number_input(
        f"Amount (max ₹{MAX_DEPOSIT:,} per deposit)", min_value=0, step=100, key="dep_amt"
    )
    if st.button("Deposit", type="primary"):
        user = authenticate(data, account_no, pin)
        if user is None:
            return
        if amount <= 0:
            st.error("Enter an amount greater than 0.")
        elif amount > MAX_DEPOSIT:
            st.error(f"A single deposit can't exceed ₹{MAX_DEPOSIT:,}.")
        else:
            user["balance"] += int(amount)
            Bank.save(data)
            st.success(f"Deposited ₹{int(amount):,}.")
            balance_card(user)
 
 
def page_withdraw(data):
    st.subheader("Withdraw money")
    account_no, pin = login_fields("wd")
    amount = st.number_input("Amount", min_value=0, step=100, key="wd_amt")
    if st.button("Withdraw", type="primary"):
        user = authenticate(data, account_no, pin)
        if user is None:
            return
        if amount <= 0:
            st.error("Enter an amount greater than 0.")
        elif user["balance"] < amount:
            st.error(f"Insufficient funds. Your balance is ₹{user['balance']:,}.")
        else:
            user["balance"] -= int(amount)
            Bank.save(data)
            st.success(f"Withdrew ₹{int(amount):,}.")
            balance_card(user)
 
 
def page_details(data):
    st.subheader("Account details")
    account_no, pin = login_fields("det")
    if st.button("Show details", type="primary"):
        user = authenticate(data, account_no, pin)
        if user is None:
            return
        balance_card(user)
        st.table(
            {
                "Name": user["name"],
                "Age": user["age"],
                "Contact": user["contact"],
                "Email": user["email"],
            }
        )
 
 
def page_update(data):
    st.subheader("Update details")
    st.caption("Leave a field empty to keep it unchanged. Account number and balance can't be edited.")
    account_no, pin = login_fields("upd")
    c1, c2 = st.columns(2)
    name = c1.text_input("New name", key="upd_name")
    new_pin = c2.text_input("New PIN", type="password", max_chars=4, key="upd_newpin")
    c3, c4 = st.columns(2)
    age = c3.text_input("New age", key="upd_age")
    contact = c4.text_input("New contact", key="upd_contact")
    email = st.text_input("New email", key="upd_email")
 
    if st.button("Save changes", type="primary"):
        user = authenticate(data, account_no, pin)
        if user is None:
            return
 
        if new_pin and not (new_pin.isdigit() and len(new_pin) == 4):
            st.error("PIN must be exactly 4 digits.")
            return
        if age and not (age.isdigit() and int(age) >= 18):
            st.error("Age must be a number, 18 or above.")
            return
        if contact and not contact.isdigit():
            st.error("Contact number must contain digits only.")
            return
 
        if name.strip():
            user["name"] = name.strip()
        if new_pin:
            user["pin"] = int(new_pin)
        if age:
            user["age"] = int(age)
        if contact:
            user["contact"] = contact.strip()
        if email.strip():
            user["email"] = email.strip()
 
        Bank.save(data)
        st.success("Details updated.")
 
 
def page_delete(data):
    st.subheader("Close account")
    st.warning("Closing an account is permanent.")
    account_no, pin = login_fields("del")
    confirm = st.checkbox("I want to permanently close this account")
    if st.button("Close account", type="primary"):
        user = authenticate(data, account_no, pin)
        if user is None:
            return
        if not confirm:
            st.error("Tick the box to confirm.")
            return
        data.remove(user)
        Bank.save(data)
        st.success("Account closed.")
 
 
# ---------------------------------------------------------------------- main
PAGES = {
    "Open account": page_create,
    "Deposit": page_deposit,
    "Withdraw": page_withdraw,
    "Account details": page_details,
    "Update details": page_update,
    "Close account": page_delete,
}
 
st.title("🏦 Bank")
choice = st.sidebar.radio("Menu", list(PAGES.keys()))
PAGES[choice](Bank.load())
 


        
        