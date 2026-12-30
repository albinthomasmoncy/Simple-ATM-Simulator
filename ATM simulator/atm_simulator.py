"""Simple ATM Simulator - Week 1 mini project."""

from datetime import datetime  # modules

CORRECT_PIN = "1234"
MAX_ATTEMPTS = 3


def login():
    """Ask for the PIN. Return True if correct within the allowed attempts."""
    for attempt in range(1, MAX_ATTEMPTS + 1):
        pin = input("Enter your 4-digit PIN: ").strip()
        if pin == CORRECT_PIN:
            print("Login successful.")
            return True
        print(f"Wrong PIN. Attempts left: {MAX_ATTEMPTS - attempt}")
    print("Card blocked. Please contact your bank.")
    return False


def get_amount(prompt):
    """Read a positive whole-rupee amount. Return None if invalid."""
    text = input(prompt).strip()
    if text.isdecimal() and int(text) > 0:
        return int(text)
    print("Enter a positive whole number.")
    return None


def record(history, action, amount):
    """Add a transaction to the history list."""
    time = datetime.now().strftime("%d-%m-%Y %H:%M")
    history.append(f"{time} | {action.upper():<8} | Rs. {amount}")


def check_balance(balance):
    print(f"Current balance: Rs. {balance}")


def deposit(balance, history):
    amount = get_amount("Amount to deposit: Rs. ")
    if amount is not None:
        balance += amount
        record(history, "deposit", amount)
        print(f"Deposited Rs. {amount}.")
        check_balance(balance)
    return balance


def withdraw(balance, history):
    amount = get_amount("Amount to withdraw: Rs. ")
    if amount is None:
        return balance
    if amount % 100 != 0:
        print("Amount must be a multiple of 100.")
    elif amount > balance:
        print("Insufficient balance.")
    else:
        balance -= amount
        record(history, "withdraw", amount)
        print(f"Please collect Rs. {amount}.")
        check_balance(balance)
    return balance


def show_history(history):
    if not history:
        print("No transactions yet.")
        return
    print("Last 5 transactions:")
    for entry in history[-5:]:  # list slicing
        print(entry)


def main():
    print("===== SIMPLE ATM =====")
    if not login():
        return

    balance = 5000
    history = []

    while True:
        print("\n1. Check balance\n2. Deposit\n3. Withdraw\n4. History\n5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            check_balance(balance)
        elif choice == "2":
            balance = deposit(balance, history)
        elif choice == "3":
            balance = withdraw(balance, history)
        elif choice == "4":
            show_history(history)
        elif choice == "5":
            print("Thank you. Goodbye!")
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()