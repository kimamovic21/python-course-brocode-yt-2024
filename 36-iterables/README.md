# 36 - Iterables

An iterable is an object that can provide its elements one at a time. A `for` loop can iterate over common collections such as lists, tuples, dictionaries, and strings. Ordered iterables can also be traversed in reverse with the built-in `reversed()` function.

## `main.py`: iterating over a list

- `colors` is a list of three color names.
- The `for` loop visits each list item in order and prints it.

## `numbers.py`: reverse iteration over a tuple

- `numbers` is a tuple containing five strings.
- `reversed(numbers)` produces the values in reverse order for the `for` loop to print.

## `fruits.py`: reverse iteration over a tuple

- `fruits` is a tuple containing six fruit names.
- The loop uses `reversed()` to print the fruit names from last to first.

## `dict.py`: iterating over dictionary items

- `my_dictionary` maps letter keys to string values.
- Calling `.items()` provides each key-value pair to the loop.
- The f-string formats each pair as `key : value`.

## `names.py`: iterating over a string

- `name` stores the string `"Bro Code"`.
- The loop visits each character, including the space, and prints the characters on one line separated by spaces.

## Run an example

Open any Python file in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: `for` statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements)
- [Python glossary: iterable](https://docs.python.org/3/glossary.html#term-iterable)
- [Python documentation: `reversed()`](https://docs.python.org/3/library/functions.html#reversed)
- [Python documentation: dictionary views and `.items()`](https://docs.python.org/3/library/stdtypes.html#dict.items)