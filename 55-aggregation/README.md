# 55 - Aggregation

Aggregation is an object relationship where one object stores or uses other objects. In this example, a `Library` contains a collection of `Book` objects. The classes remain separate: a `Book` is created independently and then added to the library.

## `main.py`: a library containing books

- `Book` represents a book with a `title` and an `author`.
- `Library` stores its `name` and initializes an empty `books` list.
- `add_book(book)` adds a `Book` object to the library's collection.
- `list_books()` returns formatted strings for the books currently in the collection.
- The example creates three books, adds them to a library, then prints the library name and each book.

The class relationship is implemented by storing references in a list; Python does not enforce a particular ownership or lifetime policy for these objects.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. The terminal prints the library name followed by its books and authors.

## Further reading

- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html)
- [Python tutorial: data structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python glossary: object](https://docs.python.org/3/glossary.html#term-object)