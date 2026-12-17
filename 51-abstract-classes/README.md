# 51 - Abstract Classes

An abstract class defines a common interface for related classes. It can declare methods that subclasses are required to implement, while preventing instances of the abstract class itself from being created.

## `main.py`: abstract vehicle actions

- `Vehicle` inherits from `ABC`, Python's abstract base class helper.
- The `@abstractmethod` decorator marks `go()` and `stop()` as required methods for concrete subclasses.
- `Car`, `Motorcycle`, and `Boat` each implement both methods with vehicle-specific messages.
- The program creates one instance of each concrete class and calls its `go()` and `stop()` methods, so all six messages appear in the terminal.
- A `Vehicle` object cannot be instantiated directly until its abstract methods are implemented.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The six vehicle action messages should appear in the integrated terminal.

## Further reading

- [Python documentation: `abc` — Abstract Base Classes](https://docs.python.org/3/library/abc.html)
- [Python tutorial: inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance)
- [Python glossary: abstract base class](https://docs.python.org/3/glossary.html#term-abstract-base-class)