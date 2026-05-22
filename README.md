# Banking App — Python

![Language](https://img.shields.io/badge/Language-Python-blue?style=for-the-badge&logo=python)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey?style=for-the-badge)
![Paradigm](https://img.shields.io/badge/Paradigm-Procedural-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge)

A console-based banking application written in Python. Supports Savings and Credit accounts with deposit, withdrawal, balance tracking, and input validation.

---

## Overview

The app allows a user to create one bank account (Savings or Credit), deposit and withdraw funds, and view account details at any time. All input is validated — invalid entries are rejected with clear error messages and the user is re-prompted.

Savings accounts earn 3% interest. Credit accounts carry 15% interest and allow the balance to go negative up to a $1,000 credit limit.

---

## File Structure

```
python-banking-app/
│
├── banking_app.py      # Main application — all logic and menu
└── README.md
```

---

## How to Run

**Requirements:** Python 3.x — no external libraries needed.

```bash
python banking_app.py
```

---

## Menu Options

```
1. Create Account       Create a Savings or Credit account
2. View Account Details Display type, name, balance, rate, and credit limit
3. Deposit              Add funds — validates amount is positive and numeric
4. Withdraw             Remove funds — enforces balance and credit limit rules
5. Exit                 Quit the application
```

---

## Account Types

| Feature | Savings | Credit |
|---|---|---|
| Interest Rate | 3% | 15% |
| Credit Limit | None | $1,000.00 |
| Negative Balance | Not allowed | Allowed up to credit limit |

---

## Input Validation

Every input is validated before being accepted:

- Account type must be `Savings` or `Credit`
- Name cannot be empty
- Deposit and withdrawal amounts must be numeric and greater than $0
- Withdrawals are rejected if they exceed `balance + credit limit`
- All invalid entries show a clear error message and re-prompt the user

---

## Sample Output

```
Welcome to Banking App

========== Banking App ==========
1. Create Account
2. View Account Details
3. Deposit
4. Withdraw
5. Exit
=================================
Select an option (1-5): 1
Account type (Savings/Credit): Credit
Your full name: John Smith

Credit account created for John Smith!
Credit limit: $1000.00
Interest rate: 15.0%

Select an option (1-5): 3
Deposit amount: $500
Deposit successful. New balance: $500.00

Select an option (1-5): 4
Withdraw amount: $1200
Exceeds available balance. Maximum you can withdraw: $1500.00

Withdraw amount: $1200
Withdrawal successful. New balance: $-700.00

Select an option (1-5): 2

--- Account Details ---
Account Type  : Credit
Account Holder: John Smith
Balance       : $-700.00
Interest Rate : 15.0%
Credit Limit  : $1000.00
Available     : $300.00
-----------------------

Select an option (1-5): 5
Thank you for using Banking App. Goodbye!
```

---

## Python Concepts Demonstrated

| Concept | How It Is Applied |
|---|---|
| Functions | Each feature is its own function — `create_account()`, `deposit()`, `withdraw()`, `print_details()` |
| Dictionaries | Account data stored as a dictionary with keys for type, name, balance, rate, and credit limit |
| While Loops | Main menu loop and input validation loops both use `while True` with `break` on valid input |
| Exception Handling | `try/except ValueError` catches non-numeric input for amounts |
| Conditionals | Account type, balance checks, and credit limit logic all use `if/elif/else` |
| f-strings | All formatted output uses Python f-strings |
| `__main__` guard | Entry point uses `if __name__ == "__main__"` for clean execution |

---

## Future Improvements

- [ ] Support multiple accounts per session
- [ ] Apply interest calculation on balance
- [ ] Save and load account data from a file
- [ ] Add transaction history

---

## Author

**Bibek Chaudhary**
📧 bibekchaudhary6362@gmail.com
🐙 [github.com/bibekchaudhary6362-hash](https://github.com/bibekchaudhary6362-hash)

---

*Built in Python · Shared for portfolio and educational purposes*
