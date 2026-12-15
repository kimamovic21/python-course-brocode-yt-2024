# 44 - Banking Program

This lesson builds a small menu-driven banking simulation. It keeps an account balance in a module-level variable and uses functions to display, deposit, and withdraw funds.

> **Educational simulation only:** This program does not connect to a bank, create accounts, store transactions, or handle real money. The balance resets to `0` each time the program starts. It uses floating-point numbers for simplicity; real financial software should use decimal arithmetic and substantially more validation and security.

## `main.py`: menu and account operations

- `balance` stores the account balance while the program is running.
- `show_balance()` displays the current value without modifying it.
- `deposit()` asks for an amount, rejects non-numeric and non-positive values, and adds a valid amount to the balance.
- `withdraw()` rejects non-numeric and non-positive amounts and prevents withdrawals greater than the current balance.
- Both transaction functions use `global balance` because they assign to the module-level variable.
- `main()` displays a menu and uses `match`/`case` to select an action. Entering `4` exits; any other unsupported choice displays an error.
- The `if __name__ == "__main__":` guard starts the menu when this file is run directly.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. Enter menu choices and amounts in the integrated terminal.

## Further reading

- [Python tutorial: defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python tutorial: `match` statements](https://docs.python.org/3/tutorial/controlflow.html#match-statements)
- [Python tutorial: exception handling](https://docs.python.org/3/tutorial/errors.html#handling-exceptions)
- [Python documentation: floating-point arithmetic](https://docs.python.org/3/tutorial/floatingpoint.html)
