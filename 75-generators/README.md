# 75 - Dataclasses

Although this folder is named `75-generators`, its example demonstrates a dataclass. The `@dataclass` decorator generates common methods from a class's annotated fields, including an initializer, a representation, and equality comparison.

## `main.py`: a `Person` dataclass

- The `Person` fields are `name`, `age`, `password`, and `is_alive`. The last field defaults to `True` when no value is supplied.
- `field(repr=False)` leaves `password` out of the generated representation when a person is printed. It does not protect the password or remove it from the object, and the generated equality comparison still considers it.
- `__post_init__()` runs after the generated initializer and raises `ValueError` if `age` is negative.
- The example creates two people and prints their generated representations. It then compares them with `==`, which returns `False` because their field values differ.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The two people and the comparison result appear in the integrated terminal.

## Further reading

- [Python documentation: `dataclasses`](https://docs.python.org/3/library/dataclasses.html)
- [Python documentation: post-init processing](https://docs.python.org/3/library/dataclasses.html#post-init-processing)