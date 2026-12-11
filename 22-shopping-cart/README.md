# 22 - Shopping Cart

This program collects food items and their prices, then prints a receipt with the total cost.

## How `main.py` works

- The program starts with two empty lists: `foods` stores item names, and `prices` stores the corresponding prices. Matching items have the same index in both lists.
- A `while` loop asks for food items. Enter `q` or `quit` (uppercase and lowercase are accepted) to finish adding items.
- For each item, the program asks for a price, converts it to a number with `float()`, and adds the item and price to their respective lists.
- The `for` loop uses `range(len(foods))` to visit each list index, print a numbered receipt row, and add each price to `total`.
- The f-string format specifiers align the item names and prices, and display prices with two decimal places.
- Finally, the program prints the total and a thank-you message. If the cart is empty, the receipt total is `$0.00`.

## Run the program

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Enter each item and price in the integrated terminal, then enter `q` to print the receipt.

## Further reading

- [Python tutorial: lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)
- [Python tutorial: `while` statements](https://docs.python.org/3/tutorial/controlflow.html#while-statements)
- [Python documentation: format specification mini-language](https://docs.python.org/3/library/string.html#format-specification-mini-language)