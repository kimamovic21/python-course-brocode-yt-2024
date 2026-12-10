# 12 - String Methods

This lesson demonstrates built-in Python operations and methods for measuring, changing, searching, and checking strings.

## How `main.py` works

- The program asks for a name and greets the user.
- `len(name)` counts the characters in the entered name.
- `upper()`, `lower()`, and `title()` return uppercase, lowercase, and title-cased versions of the name.
- `find("P")` returns the index of the first uppercase `P`. String searches are case-sensitive; if the character is not found, `find()` returns `-1`.
- `capitalize()` returns the name with its first character capitalized.
- `isdigit()` and `isnumeric()` return Boolean values indicating whether all characters in the string are digits or numeric characters. The program displays both results separately.
- The phone-number example removes hyphens with `replace("-", "")` and prints the updated string.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Enter a name and phone number in the integrated terminal when prompted.

## Further reading

- [Python documentation: string methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [Python documentation: `len()`](https://docs.python.org/3/library/functions.html#len)
- [Python documentation: `input()`](https://docs.python.org/3/library/functions.html#input)
