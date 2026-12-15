# 40 - Modules

A Python module is a `.py` file containing code that can be imported and reused by another Python file. This lesson uses the built-in `math` module and a custom module in the same folder.

## `example.py`: defining reusable code

- The file imports Python's built-in `math` module.
- `pi` exposes `math.pi` as a module variable.
- `square()` and `cube()` return the input raised to the second and third powers.
- `circumference()` and `area()` use `math.pi` to calculate a circle's circumference and area from its radius.

## `main.py`: importing and using a module

- `import example` makes the names defined in `example.py` available through the `example` module namespace.
- The program reads `example.pi` and calls the module functions using the `example.function_name()` form.
- It prints the value of pi, the square and cube of 3, the circumference for radius 3, and the area for radius 4.

Because `main.py` and `example.py` are in the same folder, Python can import the custom module when `main.py` runs from that folder.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: modules](https://docs.python.org/3/tutorial/modules.html)
- [Python documentation: the `math` module](https://docs.python.org/3/library/math.html)
- [Python documentation: `import` statement](https://docs.python.org/3/reference/simple_stmts.html#import)
