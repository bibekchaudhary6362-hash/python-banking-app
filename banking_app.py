# Banking App
# A simple console-based banking application.
# Supports Savings and Credit accounts with deposit, withdrawal, and account details.

account = None  # No account exists at startup


def create_account():
    """Create a new Savings or Credit account."""
    acc_type = input("Account type (Savings/Credit): ").capitalize()
    while acc_type not in ["Savings", "Credit"]:
        print("Invalid account type. Please enter Savings or Credit.")
        acc_type = input("Account type (Savings/Credit): ").capitalize()

    name = input("Your full name: ").strip()
    while not name:
        print("Name cannot be empty.")
        name = input("Your full name: ").strip()

    rate = 0.03 if acc_type == "Savings" else 0.15
    credit_limit = 1000.0 if acc_type == "Credit" else 0.0

    account = {
        "type": acc_type,
        "name": name,
        "balance": 0.0,
        "rate": rate,
        "credit_limit": credit_limit
    }

    print(f"\n{acc_type} account created for {name}!")
    if acc_type == "Credit":
        print(f"Credit limit: ${credit_limit:.2f}")
    print(f"Interest rate: {rate * 100}%")

    return account


def print_details(account):
    """Display account details."""
    if not account:
        print("Error: No account exists. Please create an account first.")
        return

    print(f"\n--- Account Details ---")
    print(f"Account Type  : {account['type']}")
    print(f"Account Holder: {account['name']}")
    print(f"Balance       : ${account['balance']:.2f}")
    print(f"Interest Rate : {account['rate'] * 100}%")
    if account['type'] == "Credit":
        print(f"Credit Limit  : ${account['credit_limit']:.2f}")
        available = account['balance'] + account['credit_limit']
        print(f"Available     : ${available:.2f}")
    print("-----------------------")


def deposit(account):
    """Deposit funds into the account."""
    if not account:
        print("Error: No account exists. Please create an account first.")
        return

    while True:
        try:
            amount = float(input("Deposit amount: $"))
            if amount <= 0:
                print("Amount must be greater than $0. Please try again.")
            else:
                account["balance"] += amount
                print(f"Deposit successful. New balance: ${account['balance']:.2f}")
                break
        except ValueError:
            print("Invalid input. Please enter a numeric value (e.g. 100 or 50.25).")


def withdraw(account):
    """Withdraw funds from the account."""
    if not account:
        print("Error: No account exists. Please create an account first.")
        return

    while True:
        try:
            amount = float(input("Withdraw amount: $"))
            if amount <= 0:
                print("Amount must be greater than $0. Please try again.")
            else:
                max_withdraw = account["balance"] + account["credit_limit"]
                if amount > max_withdraw:
                    print(f"Exceeds available balance. Maximum you can withdraw: ${max_withdraw:.2f}")
                else:
                    account["balance"] -= amount
                    print(f"Withdrawal successful. New balance: ${account['balance']:.2f}")
                    break
        except ValueError:
            print("Invalid input. Please enter a numeric value (e.g. 100 or 50.25).")


def display_menu():
    """Display the main menu."""
    print("\n========== Banking App ==========")
    print("1. Create Account")
    print("2. View Account Details")
    print("3. Deposit")
    print("4. Withdraw")
    print("5. Exit")
    print("=================================")


def main():
    """Main program loop."""
    global account
    print("Welcome to Banking App")

    while True:
        display_menu()
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            account = create_account()

        elif choice == "2":
            print_details(account)

        elif choice == "3":
            deposit(account)

        elif choice == "4":
            withdraw(account)

        elif choice == "5":
            print("\nThank you for using Banking App. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()