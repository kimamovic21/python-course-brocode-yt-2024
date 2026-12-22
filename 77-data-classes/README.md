# 77 - Generators

Although this folder is named `77-data-classes`, its example demonstrates generator functions. A generator function uses `yield` to produce values one at a time, pausing between values until the next one is requested.

## `main.py`: counting and reading a file

- `count_to(n)` yields integers from 1 through `n`. The first loop prints each value for the number entered by the user.
- `read_file(file_path)` opens a text file and yields each line after `strip()` removes leading and trailing whitespace. The second loop consumes the generator and prints the lines.
- `Path(__file__).resolve().parent` locates this lesson's folder. The program reads the included `test.txt` beside `main.py`, regardless of the current working directory.
- The file remains open while the generator is being consumed and closes when iteration completes.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. Enter an integer in the integrated terminal to see the count, followed by the contents of `test.txt`.

## Further reading

- [Python tutorial: generators](https://docs.python.org/3/tutorial/classes.html#generators)
- [Python documentation: the `yield` expression](https://docs.python.org/3/reference/expressions.html#yield-expressions)
- [Python documentation: `pathlib`](https://docs.python.org/3/library/pathlib.html)