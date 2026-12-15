# 45 - Slot Machine

This lesson builds a small slot machine game with random symbols, wagers, and a balance that changes based on the spin. It is an educational simulation only and does not involve real money or gambling services.

## `main.py`: spinning and payouts

- `spin_row()` uses `random.choice()` in a list comprehension to select three symbols.
- `calculate_payout(row, bet)` returns `10` times the bet for three sevens, `5` times the bet for any other three matching symbols, `2` times the bet when any two symbols match, or `0` when none match.
- `main()` starts with a balance of `$100`, asks the player for a wager, and exits when the player enters `0` or runs out of money.
- Non-numeric input and bets larger than the current balance are rejected.
- The wager is deducted before the spin, then any payout is added back to the balance. Payout values are the total amount credited, not the net profit.
- The `if __name__ == "__main__":` guard starts the game when the file is run directly.

## Run the game

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. Enter a wager in the integrated terminal, or enter `0` to quit.

## Further reading

- [Python documentation: `random.choice()`](https://docs.python.org/3/library/random.html#random.choice)
- [Python tutorial: list comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)
- [Python tutorial: `while` statements](https://docs.python.org/3/reference/compound_stmts.html#the-while-statement)