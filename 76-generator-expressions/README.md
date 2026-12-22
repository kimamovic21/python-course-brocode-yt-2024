# 76 - Generator Expressions

A generator expression produces values one at a time as they are requested, rather than building a complete list first. It uses parentheses around an expression followed by a `for` clause and an optional condition.

## `main.py`: three examples

- The first generator counts from 1 through the integer entered by the user. The loop prints each value.
- The second generator reads `test.txt` line by line and uses `strip()` to remove leading and trailing whitespace. It is consumed while the file is open.
- The third generator filters for even numbers from 1 through the second entered integer and yields their squares.
- `Path(__file__).resolve().parent` locates this lesson's folder, so `test.txt` is read from beside `main.py` regardless of the current working directory.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. Enter an integer for each prompt in the integrated terminal. The program prints the count, the lines from `test.txt`, and the even squares.

## Further reading

- [Python tutorial: generator expressions](https://docs.python.org/3/tutorial/classes.html#generator-expressions)
- [Python documentation: generator expressions](https://docs.python.org/3/reference/expressions.html#generator-expressions)
- [Python documentation: `pathlib`](https://docs.python.org/3/library/pathlib.html)