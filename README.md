# 🏧 ATM Machine System

A console-based ATM Machine application built using **Python**, **JSON**, and **MySQL**.  
It simulates basic ATM operations such as authentication, balance check, deposit, withdrawal, and transaction history.

---

## 🚀 Features

- User login with Account Number & PIN  
- Check balance  
- Deposit & withdraw money  
- View transaction history  
- JSON-based data storage  
- MySQL-based transaction management  

---

## 🛠️ Technologies Used

- Python  
- JSON  
- MySQL  

---

## ▶️ How to Run

```bash
git clone https://github.com/jigyasa-b31/ATM-machine.git
cd ATM-machine
python atm.py
```

---

## 🗄️ Database Setup

```sql
CREATE DATABASE atm_db;
USE atm_db;

CREATE TABLE transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    account_no VARCHAR(10),
    type VARCHAR(20),
    amount INT,
    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```
---

## 👩‍💻 Author
**Jigyasa**