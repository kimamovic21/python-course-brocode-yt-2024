# 60 - Magic Methods (Dunder Methods)

Magic methods are special methods with names that begin and end with double underscores. Python calls them automatically for built-in operations, allowing a class to define how its objects are initialized, represented, and compared.

## `main.py`: defining and comparing books

- `__init__(self, title, author)` initializes each `Book` object's attributes when it is created.
- `__str__(self)` defines the readable text shown by `print(book)`.
- `__eq__(self, other)` defines how the `==` operator compares two books. Here, both the title and author must match. It returns `NotImplemented` when comparing a `Book` with another type.
- The example prints one book, then compares it with a book having the same details and another book with a different title.

The output is the book description, followed by `True` and `False`.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The output appears in the integrated terminal.

## Further reading

- [Python data model: customizing class behavior](https://docs.python.org/3/reference/datamodel.html#special-method-names)
- [Python documentation: `object.__str__()`](https://docs.python.org/3/reference/datamodel.html#object.__str__)
- [Python documentation: rich comparison methods](https://docs.python.org/3/reference/datamodel.html#object.__eq__)