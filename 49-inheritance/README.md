# 49 - Inheritance

Inheritance lets a child class reuse attributes and methods from a parent class. In this example, `Animal` is the parent class, and `Dog`, `Cat`, and `Mouse` are child classes.

## `main.py`: inheriting shared behavior

- `Animal.__init__()` initializes each animal's `name` and sets `is_alive` to `True`.
- `eat()` and `sleep()` are defined once in `Animal`.
- `Dog`, `Cat`, and `Mouse` inherit from `Animal`. Their `pass` statements indicate that they add no behavior of their own.
- Creating each child object calls the inherited initializer, so each object gets its own name and alive status.
- The final print statements access an inherited attribute and call inherited methods on the child objects.

This demonstrates code reuse: child classes can use parent behavior without redefining it.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. You can also use the **Run Python File** button in the editor.

## Further reading

- [Python tutorial: inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance)
- [Python tutorial: multiple inheritance](https://docs.python.org/3/tutorial/classes.html#multiple-inheritance)
- [Python glossary: inheritance](https://docs.python.org/3/glossary.html#term-inheritance)