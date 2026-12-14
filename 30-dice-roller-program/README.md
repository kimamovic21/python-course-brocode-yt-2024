# 30 - Dice Roller Program

This folder contains two dice-roller versions. Both generate random die values, display dice faces, and calculate the total.

## `main.py`

- `dice_art` maps each possible roll (1-6) to a tuple containing the five rows used to draw that die face.
- `roll_dice(num_dice)` generates the requested number of values with `random.randint(1, 6)`.
- A nested loop prints each die side by side, one row at a time. The program then prints the results and their sum.
- The main loop accepts a positive whole number of dice or `q` to quit. Invalid numeric input displays an error message. There is no upper limit on the number of dice in this version.

## `try.py`

This alternative version uses the same dice-face data but limits each roll to 1-6 dice.

- Its input loop accepts `q` or `quit` in any letter case to exit.
- It converts the input to an integer and displays an error for non-numeric values or values outside the 1-6 range.
- The result and total are printed before the dice faces.

## Run a version

Open `main.py` or `try.py` in VS Code and press **Ctrl+S** to save and run that file using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Enter the number of dice in the integrated terminal.

## Further reading

- [Python documentation: `random.randint()`](https://docs.python.org/3/library/random.html#random.randint)
- [Python documentation: exceptions and `try` statements](https://docs.python.org/3/tutorial/errors.html#handling-exceptions)
- [Python tutorial: `for` statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements)