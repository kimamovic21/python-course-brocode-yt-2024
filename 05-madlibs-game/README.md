# 05 - Mad Libs Game

This program creates a short, silly story from words entered by the player. Run `main.py` in a terminal and answer each prompt.

## How `main.py` works

- The first, third, and fifth prompts collect adjectives and store them in `adjective1`, `adjective2`, and `adjective3` respectively.
- The noun prompt stores a person, animal, or thing in `noun1`.
- The verb prompt asks for a verb ending in `-ing` and stores it in `verb1`.
- The four f-strings insert the player's answers into the story. Text inside `{}` is replaced by the corresponding variable's value.

Try different kinds of words to create a new version of the story each time. The program uses `input()` to collect text, so the answers remain strings.

## Further reading

- [Python documentation: `input()`](https://docs.python.org/3/library/functions.html#input)
- [Python tutorial: formatted string literals](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals)