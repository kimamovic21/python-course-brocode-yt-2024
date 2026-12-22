# 67 - Exception Handling

Exception handling lets a program respond to expected runtime errors instead of stopping unexpectedly. A `try` block contains code that may raise an exception; matching `except` blocks handle specific errors, and a `finally` block runs whether or not an error occurred.

## `main.py`: reading and dividing by an integer

- `input()` asks for a value, and `int()` converts it to an integer.
- The program prints `1 / number` when the conversion succeeds and the number is not zero.
- `ZeroDivisionError` handles a zero input.
- `ValueError` handles input that cannot be converted to an integer.
- `finally` prints a completion message for every attempt, including handled errors.
- Other exception types are not caught by a broad fallback, so unexpected problems remain visible.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. Enter a value in the integrated terminal. Try a nonzero integer, `0`, and text such as `hello` to see the different paths.

## Further reading

- [Python tutorial: errors and exceptions](https://docs.python.org/3/tutorial/errors.html)
- [Python documentation: built-in exceptions](https://docs.python.org/3/library/exceptions.html)