# 26 - Concession Stand Program

This program displays a concession-stand menu, collects selected items in a cart, and calculates their total price.

## How `main.py` works

- `menu` is a dictionary that maps each item name to its price, stored as a string.
- The first `for` loop iterates through the dictionary's keys and values and prints each item with its price formatted to two decimal places.
- The `while` loop repeatedly asks which item to add. Enter `q` to finish. A selection is added to `cart` only if it matches a menu key; unrecognized selections are ignored.
- Menu item names must be entered in lowercase. The `.lower()` call in the current code applies to the prompt text rather than the user's response.
- After selection ends, the program prints the cart. A second `for` loop converts each selected item's price to a number, adds it to `total`, and prints the item names.
- Finally, the program displays the total. The current total output is not formatted to a fixed number of decimal places.

## Run the program

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Select lowercase menu items in the integrated terminal and enter `q` when finished.

## Further reading

- [Python tutorial: dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
- [Python documentation: dictionary methods](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict)
- [Python tutorial: lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)
- [Python documentation: `float()`](https://docs.python.org/3/library/functions.html#float)