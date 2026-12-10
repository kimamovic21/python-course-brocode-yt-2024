# 10 - Logical Operators

This example combines comparisons with Python's logical operators to choose a weather-related message.

## How `main.py` works

The program asks for the outside temperature and converts the response to a floating-point number. `is_sunny` is set to `True`.

The `if`/`elif`/`else` chain tests these conditions:

- `temp > 20 and is_sunny`: both parts must be true, so the program prints a sunscreen reminder.
- `temp <= 20 and is_sunny`: for temperatures of 20 or below on a sunny day, it suggests wearing a hat.
- `temp > 20 and not is_sunny`: `not` reverses the Boolean value, so this condition is intended for a warm, non-sunny day.
- `else`: prints the final message if none of the earlier conditions match.

Because `is_sunny` is currently always `True`, the first two branches cover every numeric temperature. The umbrella and final branches cannot be reached unless you change `is_sunny` to `False`.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Enter a temperature in the integrated terminal when prompted.

## Further reading

- [Python tutorial: Boolean operations](https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not)
- [Python tutorial: `if` statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
- [Python documentation: comparisons](https://docs.python.org/3/library/stdtypes.html#comparisons)
