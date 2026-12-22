# 62 - `@property`

The `@property` decorator lets a method be accessed like an attribute. It is useful when an attribute needs validation or other logic while keeping a simple interface for reading, assigning, or deleting a value.

## `main.py`: rectangle properties

- `Rectangle` stores its dimensions in the internal attributes `_width` and `_height`.
- The `width` and `height` getters return each dimension formatted to one decimal place with a `cm` suffix. The values can be read like regular attributes: `rectangle.width` and `rectangle.height`.
- The setters accept positive values. Assigning zero or a negative number prints a validation message and leaves the existing dimension unchanged.
- The deleters run with `del rectangle.width` and `del rectangle.height`. Each removes the corresponding internal attribute and prints a confirmation.
- The example displays the initial dimensions, updates them, attempts invalid assignments to show validation, and finally deletes both values. It does not read a dimension after deleting it.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The getters, setter validation, and deleters print their results in the integrated terminal.

## Further reading

- [Python documentation: `property`](https://docs.python.org/3/library/functions.html#property)
- [Python Descriptor HowTo Guide](https://docs.python.org/3/howto/descriptor.html#properties)
- [Bro Code: Python `@property` tutorial](https://www.youtube.com/watch?v=HkbQ_NaH0Lc) — [getter](https://www.youtube.com/watch?v=HkbQ_NaH0Lc), [setter](https://www.youtube.com/watch?v=HkbQ_NaH0Lc&t=223s), and [deleter](https://www.youtube.com/watch?v=HkbQ_NaH0Lc&t=353s)