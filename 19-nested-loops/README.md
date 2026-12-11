# 19 - Nested Loops

This lesson introduces nested loops: a loop placed inside another loop. The folder contains two Python files.

## `main.py`

The active code uses `for x in range(1, 10)` to print the numbers 1 through 9 on one line. The commented examples are kept in the source file as lesson notes showing different combinations of nested `for` and `while` loops. In a nested loop, the inner loop completes its iterations for each iteration of the outer loop.

## `task.py`

This example asks for a number of rows, a number of columns, and a symbol. The outer loop runs once for each row, and the inner loop prints the chosen symbol once per column. After each row, `print("\n")` moves to the next line, creating a rectangle of repeated symbols.

Enter non-negative integers for the row and column counts. If either count is zero, the corresponding loop has no iterations.

## Run an example

Open the desired `.py` file in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. For `task.py`, provide the requested values in the integrated terminal.

## Further reading

- [Python tutorial: `for` statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements)
- [Python tutorial: `while` statements](https://docs.python.org/3/tutorial/controlflow.html#while-statements)
- [Python documentation: `range()`](https://docs.python.org/3/library/stdtypes.html#range)