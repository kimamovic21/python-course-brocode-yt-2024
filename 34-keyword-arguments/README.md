# 34 - Keyword Arguments

This lesson demonstrates keyword arguments and named parameters in Python. A keyword argument assigns a value to a parameter by name, such as `first="Spongebob"`. This makes a function call easier to read and allows keyword arguments to be supplied in a different order than the parameters are declared.

## `main.py`: positional and keyword arguments

- `hello(greeting, title, first, last)` accepts four required parameters and prints them as a greeting.
- The first call passes all values positionally, so the values must follow the parameter order.
- The second call combines positional arguments with keyword arguments. Positional arguments come first, followed by keyword arguments.
- The third call uses only keyword arguments in a different order, showing that the parameter names determine where the values go.
- The final call uses keyword arguments to make the meaning of each value explicit.

## `get_phone.py`: named phone number parts

- `get_phone(country, area, first, last)` combines four phone-number components into one string.
- The function call names each argument, making it clear which part of the number each value represents.
- The script prints `+1-547-000-0000`.

## `end.py`: the `end` keyword in `print()`

- The `for` loop iterates over the numbers from 1 through 10.
- `print(x, end=" ")` uses the `end` keyword argument to place a space after each number instead of starting a new line.

## `separate.py`: the `sep` keyword in `print()`

- The `print()` call receives five strings as positional arguments.
- `sep="-"` sets the separator between those values, so the output is `1-2-3-4-5`.

## Run an example

Open a Python file in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python tutorial: keyword arguments](https://docs.python.org/3/tutorial/controlflow.html#keyword-arguments)
- [Python documentation: `print()`](https://docs.python.org/3/library/functions.html#print)
