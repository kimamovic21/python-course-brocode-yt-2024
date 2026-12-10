# 15 - Formatting

This lesson demonstrates how f-string format specifiers control the appearance of numbers.

## How `main.py` works

- The program assigns decimal values to `price1` through `price4`. `price2` and `price3` are currently defined but not used in the output.
- `{price1:.2f}` displays `price1` as a fixed-point number with two digits after the decimal point.
- `{price1:>10}` right-aligns the value in a field that is at least 10 characters wide; `{price1:<10}` left-aligns it. Spaces fill any unused width.
- `{price4:,}` adds comma separators between groups of thousands.
- `{price4:,.2f}` combines comma grouping with two decimal places.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: formatted string literals](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals)
- [Python documentation: format specification mini-language](https://docs.python.org/3/library/string.html#format-specification-mini-language)