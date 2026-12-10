# 07 - Calculator

This lesson builds a simple calculator that accepts two numbers and an arithmetic operator.

## How `main.py` works

1. The program asks for an operator: `+`, `-`, `*`, `/`, or `%`.
2. It asks for two numbers and converts each response to a floating-point number with `float()`. Decimal values are accepted.
3. An `if`/`elif` chain checks the selected operator and prints the calculation and its result:
   - `+` adds the numbers.
   - `-` subtracts the second number from the first.
   - `*` multiplies the numbers.
   - `/` divides the first number by the second.
   - `%` returns the remainder after division.
4. If the operator is not supported, the `else` branch prints an invalid-operator message.

Division and modulo require a non-zero second number; entering zero causes Python to raise a `ZeroDivisionError`.

## Run the calculator

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Enter the operator and both numbers in the integrated terminal when prompted.

For example, enter `/`, `9`, and `2` to see the result of the division.

## Further reading

- [Python documentation: `input()`](https://docs.python.org/3/library/functions.html#input)
- [Python documentation: `float()`](https://docs.python.org/3/library/functions.html#float)
- [Python tutorial: `if` statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
- [Python documentation: arithmetic operations](https://docs.python.org/3/library/operator.html#mapping-operators-to-functions)