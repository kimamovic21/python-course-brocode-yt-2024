# 31 - Substitution Cipher

This program demonstrates a simple character-substitution cipher. It builds a shuffled mapping of ASCII characters and uses it to produce an encrypted-looking version of the entered message.

## How `main.py` works

- The `string` module supplies ASCII letters, digits, and punctuation. A space is added to the character set.
- The program copies this character list and shuffles the copy with `random.shuffle()`.
- `dict(zip(characters, key))` pairs each original character with its shuffled replacement.
- The program asks for a message and replaces each supported character using the mapping. Characters outside the mapping, such as many Unicode symbols, are kept unchanged.
- It prints the original and transformed messages. The mapping is not printed.

## Important security note

This is only a programming exercise, not secure encryption. A monoalphabetic substitution cipher can be broken using common techniques, Python's `random` module is not intended for cryptographic use, and the randomly generated key is not saved. Do not use this program to protect real messages or sensitive information. Use established, vetted cryptographic tools for real security.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Enter a sample message in the integrated terminal.

## Further reading

- [Python documentation: `random`](https://docs.python.org/3/library/random.html) — notes that this module is not for security purposes.
- [Python documentation: `string`](https://docs.python.org/3/library/string.html)
- [Python documentation: `zip()`](https://docs.python.org/3/library/functions.html#zip)