# 28 - Number Guessing Game

This interactive game chooses a secret number from 1 to 100 and keeps asking the player to guess until they find it.

## How `main.py` works

- `random.randint(lowest_num, highest_num)` selects the secret integer. Both endpoints are included.
- A `while` loop continues while `is_running` is `True`.
- `guess.isdigit()` checks whether the input contains digits before converting it to an integer. Non-numeric and out-of-range guesses are rejected and do not count as attempts.
- For an in-range guess, conditional statements tell the player whether the guess is too low or too high. Each valid guess, including the winning guess, increments `guesses`.
- When the player finds the secret number, the program prints the answer and number of valid guesses, then ends the loop.

## Run the game

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Enter whole-number guesses from 1 to 100 in the integrated terminal.

## Further reading

- [Python documentation: `random.randint()`](https://docs.python.org/3/library/random.html#random.randint)
- [Python tutorial: `while` statements](https://docs.python.org/3/tutorial/controlflow.html#while-statements)
- [Python documentation: string methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
