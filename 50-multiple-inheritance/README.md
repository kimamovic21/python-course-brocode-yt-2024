# 50 - Multiple Inheritance

Multiple inheritance allows a class to inherit from more than one parent class. In this example, `Fish` inherits behavior from both `Prey` and `Predator`, while those classes inherit shared animal behavior from `Animal`.

## `main.py`: animal class hierarchy

- `Animal` is the base class. It stores each animal's `name` and defines the shared `eat()` and `sleep()` methods.
- `Prey` and `Predator` each inherit from `Animal`. `Prey` adds `flee()`, and `Predator` adds `hunt()`.
- `Rabbit` inherits from `Prey`, so it can use `eat()`, `sleep()`, and `flee()`.
- `Hawk` inherits from `Predator`, so it can use `eat()`, `sleep()`, and `hunt()`.
- `Fish(Prey, Predator)` inherits from both parent classes and can use methods from both branches as well as `Animal`.
- The final method calls demonstrate the behavior available to each created object.

Python resolves inherited attributes and methods using the method resolution order (MRO). The order for `Fish` is available through `Fish.mro()`.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The inherited method calls print their messages in the integrated terminal.

## Further reading

- [Python tutorial: multiple inheritance](https://docs.python.org/3/tutorial/classes.html#multiple-inheritance)
- [Python tutorial: method resolution order](https://docs.python.org/3/tutorial/classes.html#multiple-inheritance)
- [Python data model: class method resolution order](https://docs.python.org/3/reference/datamodel.html#class.mro)