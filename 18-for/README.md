# 18 - For Loops

This lesson demonstrates how `for` loops repeat code while iterating over ranges and strings.

## Examples in `main.py`

- `range(1, 10)` generates integers from 1 through 9. The stop value, 10, is excluded.
- `reversed(range(1, 11))` iterates through the values 10 down to 1.
- `range(1, 11, 2)` uses a step of 2 to generate the odd numbers from 1 through 9.
- Iterating over `credit_card` visits each character in the string. `print(x, end=" ")` separates characters with spaces instead of starting a new line after each one.
- The final loop uses `continue` to skip the iteration where `x` is 5, so that number is not printed.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: `for` statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements)
- [Python documentation: `range()`](https://docs.python.org/3/library/stdtypes.html#range)
- [Python documentation: `continue`](https://docs.python.org/3/reference/simple_stmts.html#the-continue-statement)