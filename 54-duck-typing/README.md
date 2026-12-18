# 54 - Duck Typing

Duck typing is a style of programming where an object's supported behavior matters more than its class or inheritance. If an object provides the methods a function uses, it can be passed to that function.

## `main.py`: shared behavior without a shared parent class

- `Car` and `Motorcycle` are separate classes and do not inherit from a common vehicle class.
- Both classes provide a `start()` method.
- `start_vehicle(vehicle)` calls `vehicle.start()` without checking the object's type.
- Passing either object to `start_vehicle()` works because both objects support the required behavior.

This is the idea behind “if it walks like a duck and quacks like a duck, treat it like a duck”: compatible behavior is what matters to the caller.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The terminal prints a start message for each vehicle.

## Further reading

- [Python glossary: duck typing](https://docs.python.org/3/glossary.html#term-duck-typing)
- [PEP 544: Protocols — Structural subtyping](https://peps.python.org/pep-0544/)
- [Python typing documentation: protocols](https://docs.python.org/3/library/typing.html#typing.Protocol)