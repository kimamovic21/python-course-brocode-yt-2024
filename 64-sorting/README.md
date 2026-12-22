# 64 - Sorting

Python provides `sorted()` to return a new sorted list and `.sort()` to sort a list in place. Both support `reverse=True` for descending order and `key=` for choosing what to compare.

## `main.py`: sorting different collections

- **Lists:** `fruits.sort()` orders the list alphabetically in place. The next call sorts it in reverse alphabetical order.
- **Tuples:** `sorted(fruits)` creates a sorted list from the tuple. `tuple(...)` converts the result back to a tuple. The second call sorts it in reverse alphabetical order.
- **Dictionaries:** `sorted(fruits.items())` sorts key-value pairs by key. The `key=lambda item: item[0]` call explicitly sorts by key, while `item[1]` sorts by value. `reverse=True` changes the selected order to descending. Each result is converted back to a dictionary.
- **`Fruit` objects:** The `key` functions select either the `name` or `calories` attribute. The examples sort by each attribute in ascending and descending order. `__repr__()` provides the readable text shown for each object inside the printed list.
- Each collection is reassigned as the sorting calls proceed, so the final printed result shows its last sort order.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The sorted collections appear in the integrated terminal.

## Further reading

- [Python documentation: `sorted()`](https://docs.python.org/3/library/functions.html#sorted)
- [Python tutorial: lists and sorting](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)
- [Python documentation: list methods](https://docs.python.org/3/library/stdtypes.html#list.sort)