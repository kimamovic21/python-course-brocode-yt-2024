# 68 - File Detection

The `os.path` module provides functions for checking whether a path exists and whether it refers to a file or directory.

## `main.py`: checking `test.txt`

- `file_path` is set to the relative path `"test.txt"`. Python resolves it from the process's current working directory, not automatically from the directory containing `main.py`.
- `os.path.exists(file_path)` checks whether anything exists at that location.
- If it exists, `os.path.isfile(file_path)` checks whether it is a file. Otherwise, `os.path.isdir(file_path)` checks whether it is a directory.
- If the path does not exist, the program prints a message stating that it was not found.
- The output depends on whether `test.txt` exists in the current working directory and whether it is a file or directory.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The result appears in the integrated terminal. To see the file branch, place a `test.txt` file in the process's current working directory; use a directory named `test.txt` to see the directory branch.

## Further reading

- [Python documentation: `os.path`](https://docs.python.org/3/library/os.path.html)
- [Python documentation: `os.path.exists()`](https://docs.python.org/3/library/os.path.html#os.path.exists)
- [Python documentation: `os.path.isfile()` and `os.path.isdir()`](https://docs.python.org/3/library/os.path.html#os.path.isfile)