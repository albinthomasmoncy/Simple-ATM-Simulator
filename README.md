# Simple ATM Simulator

A command-line ATM written in Python as a Week 1 mini project.

## Features
- PIN-based login with 3 attempts
- Check balance
- Deposit money
- Withdraw money (multiples of 100, within the available balance)
- View the last 5 transactions

## Requirements
Python 3.6 or later. No external packages.

## How to Run
```bash
python atm_simulator.py
```
On some Linux and macOS systems, use `python3` instead.

## Demo Details
| Item | Value |
|---|---|
| PIN | `1234` |
| Starting balance | Rs. 5000 |

## Sample Session
```text
===== SIMPLE ATM =====
Enter your 4-digit PIN: 1234
Login successful.

1. Check balance
2. Deposit
3. Withdraw
4. History
5. Exit
Choose an option (1-5): 2
Amount to deposit: Rs. 500
Deposited Rs. 500.
Current balance: Rs. 5500
```

## Code Structure
| Function | Purpose |
|---|---|
| `login()` | Verifies the PIN |
| `get_amount()` | Reads and validates an amount |
| `record()` | Adds a transaction to the history |
| `check_balance()` | Shows the balance |
| `deposit()` | Adds money and returns the new balance |
| `withdraw()` | Removes money and returns the new balance |
| `show_history()` | Prints recent transactions |
| `main()` | Runs the menu loop |

## Concepts Practised
Print and input, data types, operators, if-else, loops, functions, modules (`datetime`), and string and list manipulation.

## Limitations
- The balance and history reset when the program closes.
- There is a single account with a PIN written in the code, so it is for learning only.
- Only whole-rupee amounts are accepted.

## Possible Improvements
- Save the balance and history to a file
- Support multiple users
- Add a change-PIN option
