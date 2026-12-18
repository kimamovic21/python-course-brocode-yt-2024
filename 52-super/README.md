# 52 - `super()`

The built-in `super()` function lets a subclass call a method from its parent class. It is often used in an overriding method to reuse the parent's behavior while adding subclass-specific behavior.

## `main.py`: extending a parent method

- `Shape` stores shared attributes (`color` and `is_filled`) and defines `describe()` to print them.
- `Circle`, `Square`, and `Triangle` inherit from `Shape`.
- Each subclass constructor calls `super().__init__(color, is_filled)` to initialize the shared attributes in the parent class.
- Each subclass overrides `describe()` to print its own area, then calls `super().describe()` to print the shared color and fill information.
- The program creates one object of each shape and calls its `describe()` method, displaying both shape-specific and inherited descriptions.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. Each shape's area and shared description should appear in the integrated terminal.

## Further reading

- [Python documentation: `super()`](https://docs.python.org/3/library/functions.html#super)
- [Python tutorial: inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance)
- [Python tutorial: overriding methods](https://docs.python.org/3/tutorial/classes.html#inheritance)