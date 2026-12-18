# 53 - Polymorphism

Polymorphism means that different object types can respond to the same method call in their own way. In this example, every shape provides an `area()` method, so the same loop can calculate and print the area of each object without checking its specific class.

## `main.py`: a shared `area()` interface

- `Shape` is an abstract base class. Its abstract `area()` method requires concrete subclasses to provide an implementation.
- `Circle`, `Square`, and `Triangle` implement `area()` using their own dimensions and formulas.
- `Pizza` inherits from `Circle`, reuses the circle's radius initialization through `super()`, and inherits its `area()` implementation.
- The `shapes` list contains different shape objects. The loop calls `area()` on each one, and Python dispatches to the implementation appropriate for that object.

The example uses `3.14` as an approximation for pi to keep the circle calculation straightforward.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The terminal prints the area of each shape in the list.

## Further reading

- [Python tutorial: inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance)
- [Python documentation: abstract base classes](https://docs.python.org/3/library/abc.html)
- [Python glossary: polymorphism](https://docs.python.org/3/glossary.html)