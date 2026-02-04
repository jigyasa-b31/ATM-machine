import json

file="users.json"

def load_users():
    with open(file,"r") as f:
        return json.load(f)
    
def save_users(users):
    with open(file,"w") as f:
        json.dump(users,f,indent=4)

def login(users):
    acc_no=input("Enter your Account No.: ")
    pin=int(input("Enter your PIN: "))

    if acc_no in users and users[acc_no]["pin"]==pin:
        print(f"WELCOME {users[acc_no]['name']}😊")
        return acc_no
    else:
        print("INVALID Account No. or PIN ❌")
        return None

def atm_menu():
    return input("""
1. Check Balance 
2. Deposit Money
3. Withdraw Money
4. Transaction History
5. Exit
""")
    
def check_balance(users,acc_no):
    print(f"Current balance: {users[acc_no]['balance']}")

from db_config import get_connection

def deposit(users,acc_no):
    amount=int(input("enter amount to deposit: "))
    users[acc_no]["balance"] += amount
    save_users(users)

    con=get_connection()
    cur=con.cursor()
    cur.execute("INSERT INTO transactions (account_no,type,amount) VALUES (%s,%s,%s)",(acc_no,"Deposit",amount))
    con.commit()
    con.close()
    print("Amount Deposited Successfully ✅")

def withdraw(users,acc_no):
    amount=int(input("Enter amount to withdraw: "))
    users[acc_no]["balance"] -= amount
    save_users(users)

    con=get_connection()
    cur=con.cursor()
    cur.execute("INSERT INTO transactions (account_no,type,amount) VALUES (%s,%s,%s)",(acc_no,"Withdraw",amount))
    con.commit()
    con.close()
    print("Amount Withdrew Successfully ✅")

    print("Please collect your cash 💸")

def view_transaction(acc_no):
    con=get_connection()
    cur=con.cursor()
    cur.execute("SELECT type,amount,date from transactions WHERE account_no=%s",(acc_no,))
    for row in cur.fetchall():
        print(row)
    cur.close()
    con.close()

users=load_users()
user=login(users)

if user:
    while True:
        choice = int(atm_menu())

        if choice == 1:
            check_balance(users,user)
        elif choice == 2:
            deposit(users,user)
        elif choice == 3:
            withdraw(users,user)
        elif choice == 4:
            view_transaction(user)
        elif choice == 5:
            print("Thank you for using ATM 🙏")
            break
        else:
            print("Invalid choice ❌")