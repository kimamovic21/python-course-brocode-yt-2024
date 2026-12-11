# 21 - Lists, Sets, and Tuples

The current `main.py` example focuses on Python sets, which store unique values and do not guarantee a particular iteration order.

## How `main.py` works

- The `fruits` set is initialized with several string values. Duplicate values would be stored only once.
- The first `for` loop iterates over the set and prints each fruit. The output order may vary because sets are unordered.
- `fruits.add("kiwi")` adds an item to the set.
- `fruits.remove("banana")` removes the specified item. `remove()` raises a `KeyError` if the item is not present.
- The set is printed after each change to show its current contents.

Although the folder name also mentions lists and tuples, this example currently demonstrates sets only.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: sets](https://docs.python.org/3/tutorial/datastructures.html#sets)
- [Python documentation: set types](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset)
- [Python tutorial: lists and tuples](https://docs.python.org/3/tutorial/datastructures.html)