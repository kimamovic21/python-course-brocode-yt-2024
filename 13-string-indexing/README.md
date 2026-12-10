# 13 - String Indexing and Slicing

This lesson uses a sample string to demonstrate how to access individual characters and extract parts of a string with indexing and slicing.

## How `main.py` works

- `credit_card[0]` accesses the first character. Python indexes start at `0`; `credit_card[2]` accesses the third character.
- `credit_card[0:4]` selects characters from index `0` up to, but not including, index `4`. The slice `credit_card[:4]` gives the same result because an omitted start defaults to the beginning.
- `credit_card[5:]` selects characters from index `5` through the end of the string.
- `credit_card[-1]` uses a negative index to access the final character.
- `credit_card[::3]` uses a step of `3`, selecting every third character.
- `credit_card[::-1]` uses a step of `-1` to return the string in reverse order.

The general slice form is `sequence[start:stop:step]`. The start index is included, while the stop index is excluded. The example uses a sample string only; do not put real payment-card details in source code.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: strings and sequences](https://docs.python.org/3/tutorial/introduction.html#strings)
- [Python documentation: common sequence operations](https://docs.python.org/3/library/stdtypes.html#common-sequence-operations)