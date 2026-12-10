# 14 - Email Slicer

This program reads an email-like string, separates its username and domain, and labels a few common domain endings.

## How `main.py` works

- `input()` collects the address, and `strip()` removes whitespace from its beginning and end.
- The program checks that the string contains exactly one `@` symbol using the `in` operator and `count()`.
- `find("@")` locates the separator. Slicing before and after that position extracts the username and domain.
- It checks that both parts are non-empty before displaying them.
- `endswith()` classifies domains ending in `.com`, `.edu`, `.gov`, or `.org`.

This is a beginner string-processing example, not a complete email validator. It does not check all email-address rules or confirm that an address exists. If the domain has another ending, the username and domain are still displayed, but no type label is printed.
The suffix checks are case-sensitive, so an uppercase ending such as `.COM` will not match `.com`.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Enter an email-like string in the integrated terminal when prompted.

## Further reading

- [Python documentation: string methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [Python documentation: common sequence operations](https://docs.python.org/3/library/stdtypes.html#common-sequence-operations)
- [Python documentation: `input()`](https://docs.python.org/3/library/functions.html#input)