# 47 - Python OOP: Classes and Methods

Object-oriented programming represents related data and behavior together in objects. A class is a blueprint for creating objects, and each object stores its own attribute values while sharing the methods defined by the class.

## `cars.py`: defining a `Car` class

- `Car` defines a reusable type with `make`, `model`, `year`, and `color` attributes.
- `__init__()` initializes each new car. `self` refers to the instance being created.
- `mileage` starts at `0`, and `for_sale` starts as `False`.
- `drive()`, `stop()`, `left_turn()`, `right_turn()`, and `park()` are instance methods. Each method uses the car's `make` attribute.
- The example creates a Toyota Camry object, prints its year, make, and model, then calls `drive()` and `park()`.

## `script1.py`: repeated class example

- This file contains the same `Car` class definition as `cars.py`, with a Honda Civic example.
- Running it prints the car's year, make, and model, then calls `drive()` and `park()`.

## Run and explore

Open `cars.py` or `script1.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. Each file creates a `Car` object and prints its details and method output in the integrated terminal.

## Further reading

- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html)
- [Python tutorial: class and instance variables](https://docs.python.org/3/tutorial/classes.html#class-and-instance-variables)
- [Python glossary: class and instance](https://docs.python.org/3/glossary.html)