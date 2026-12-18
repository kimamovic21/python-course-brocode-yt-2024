# 58 - Static Methods

A static method is a function grouped inside a class that does not need access to an instance (`self`) or to the class itself (`cls`). It is declared with `@staticmethod` and can be called directly through the class.

## `main.py`: checking a position

- `Employee` stores an employee's `name` and `position`.
- `get_info(self)` is an instance method because it uses data from a particular employee.
- `is_valid_position(position)` is a static method. It checks a position against a list of allowed roles and does not use any `Employee` instance data.
- The final line calls `Employee.is_valid_position("Rocket Scientist")` directly through the class. It prints `False` because that position is not in the allowed list.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The terminal prints the validation result.

## Further reading

- [Python documentation: static methods](https://docs.python.org/3/library/functions.html#staticmethod)
- [Python tutorial: static methods and class methods](https://docs.python.org/3/library/functions.html#staticmethod)
- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html)