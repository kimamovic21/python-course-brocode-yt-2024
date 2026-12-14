# 32 - Functions

This folder contains three examples showing how to define and call functions, return results, and format output.

## `main.py`: function parameters and the entry point

- `happy_birthday(name, age)` accepts two parameters and prints a personalized birthday message.
- `main(name, age)` organizes the program by calling `happy_birthday()` with its arguments.
- The `if __name__ == "__main__":` guard calls `main("Joe", 21)` only when this file is run directly, not when it is imported as a module.
- The function docstrings describe the functions and their parameters.

## `return.py`: returning values

- `add()`, `subtract()`, `multiply()`, and `divide()` each calculate a result and return it to the caller.
- The final calls pass `1` and `2` to each function and print the returned values.
- `divide()` uses Python division, so its result is a floating-point number. This example uses a non-zero divisor.

## `invoice.py`: formatting function output

- `display_invoice(username, amount, due_date)` takes customer and invoice details as parameters.
- The f-string formats `amount` to two decimal places with `:.2f`.
- The function is called with sample values to print an example invoice.

## Run an example

Open the desired `.py` file in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python tutorial: return statements](https://docs.python.org/3/tutorial/controlflow.html#returning-values)
- [Python tutorial: `__main__` and modules](https://docs.python.org/3/library/__main__.html)
- [Python tutorial: formatted string literals](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals)
