# 56 - Composition

Composition is an object-oriented design technique where an object is built from other objects. Instead of inheriting behavior, a class holds references to instances of other classes and uses them as parts of its own state.

## `main.py`: a car composed of parts

- `Engine` stores a horsepower value.
- `Wheel` stores a wheel size.
- `Car` creates an `Engine` object and a list of four `Wheel` objects in its initializer.
- `display_car()` accesses those composed objects to return the car's make, model, horsepower, and wheel size.
- The program creates a Ford Mustang and a Chevrolet Corvette, then prints each car's details.

The `Car` class has an engine and wheels: it does not inherit from either class. This is the composition relationship demonstrated in the example.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The terminal prints the details of both cars.

## Further reading

- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html)
- [Python documentation: data model](https://docs.python.org/3/reference/datamodel.html)
- [Composition over inheritance (Python FAQ)](https://docs.python.org/3/faq/programming.html)