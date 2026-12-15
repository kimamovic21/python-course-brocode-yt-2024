# 42 - `if __name__ == "__main__"`

Python sets a module's `__name__` variable to `"__main__"` when the file is run directly. When another file imports it, `__name__` is set to the module's name instead. The `if __name__ == "__main__":` guard lets a module provide reusable functions without automatically running its command-line behavior during import.

## `calculator.py`: reusable calculator module

- The arithmetic functions `add()`, `subtract()`, `multiply()`, and `divide()` provide reusable operations.
- `calculate()` selects an operation using `match` and raises `ValueError` for division by zero or an unsupported operator.
- `main()` asks for an operator and two numbers, calculates the result, and displays it.
- The final `if __name__ == "__main__":` block calls `main()` only when `calculator.py` is run directly. Importing the module defines its functions without prompting for input.

## `app.py`: importing and using the calculator

- `import calculator` imports the module. Because `calculator.py` is imported, its guarded `main()` function does not run.
- The script calls the arithmetic functions through the `calculator` namespace and prints their results.
- `calculate("*", 7, 3)` demonstrates the dispatcher function.

## Run the examples

Open `app.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. To try the interactive calculator, open `calculator.py` and run it directly; enter an operator and two numbers in the integrated terminal.

## Further reading

- [Python tutorial: modules and `__name__`](https://docs.python.org/3/tutorial/modules.html)
- [Python FAQ: `__name__ == "__main__"`](https://docs.python.org/3/faq/programming.html#what-does-the-if-name-main-do)
- [Python documentation: `__main__` — top-level code environment](https://docs.python.org/3/library/__main__.html)