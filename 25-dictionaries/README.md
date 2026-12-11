# 25 - Dictionaries

This example stores country-capital pairs in a Python dictionary and demonstrates how to add and retrieve an entry.

## How `main.py` works

- `capitals` is a dictionary. Each country name is a key and its capital city is the associated value.
- `capitals.update({"Germany": "Berlin"})` adds the Germany–Berlin key-value pair to the dictionary.
- `capitals.get("Germany")` retrieves the value associated with the `"Germany"` key, and `print()` displays `Berlin`. `get()` returns `None` if the key does not exist, rather than raising a `KeyError`.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
- [Python documentation: dictionary methods](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict)