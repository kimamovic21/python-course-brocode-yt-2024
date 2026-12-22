# 63 - Lambda Functions

A lambda is a small anonymous function written as a single expression. It can accept multiple arguments, and its expression result is returned automatically.

## `main.py`: lambda examples

- `double` accepts one number and returns it multiplied by two.
- `add` accepts two numbers and returns their sum.
- `max_value` and `min_value` compare two numbers with conditional expressions and return the larger or smaller value.
- `full_name` accepts a first and last name and joins them with a space.
- `is_even` checks whether a number is divisible by two and returns a Boolean.
- `age_check` returns `True` for an age of at least 18 and `False` otherwise.
- The `print()` calls at the end invoke each lambda and display its result in the terminal.

Lambda functions are useful for short expressions. For longer logic or reusable functions, a regular `def` function is generally easier to read.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The results appear in the integrated terminal.

## Further reading

- [Python Language Reference: lambda expressions](https://docs.python.org/3/reference/expressions.html#lambda)
- [Python tutorial: lambda expressions](https://docs.python.org/3/tutorial/controlflow.html#lambda-expressions)