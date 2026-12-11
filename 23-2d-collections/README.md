# 23 - 2D Collections

This lesson stores several food groups in a nested list and demonstrates how to access, update, and iterate over its values.

## How `main.py` works

- `fruits`, `vegetables`, and `meats` are individual lists of strings.
- `groceries = [fruits, vegetables, meats]` places those lists inside an outer list, creating a two-dimensional collection.
- Expressions such as `groceries[0][1]` use two indexes: the first selects an inner list, and the second selects an item in that list. Python indexes start at `0`.
- `groceries[0][1] = "blueberry"` changes the second item in the fruits list. Printing `groceries[0]` shows the updated list.
- The nested `for` loops visit each inner collection and each food item within it. Each food is printed on its own line, with a blank line after each group.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)
- [Python tutorial: nested list comprehensions](https://docs.python.org/3/tutorial/datastructures.html#nested-list-comprehensions)