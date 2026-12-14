# 27 - Random Numbers

This lesson demonstrates two functions from Python's built-in `random` module: selecting a random item and shuffling a list.

## How `main.py` works

- `random.choice(options)` selects one item at random from the non-empty list of `"rock"`, `"paper"`, and `"scissors"`, then prints it.
- `random.shuffle(cards)` randomly reorders the `cards` list in place. The following `print()` displays the shuffled list; it does not create a separate shuffled copy.

The results can differ each time the program runs. The `random` module is intended for simulations and simple games, not security-sensitive randomness.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python documentation: `random`](https://docs.python.org/3/library/random.html)
- [Python documentation: `random.choice()`](https://docs.python.org/3/library/random.html#random.choice)
- [Python documentation: `random.shuffle()`](https://docs.python.org/3/library/random.html#random.shuffle)