# 46 - Hangman Game

This folder contains a Hangman word-guessing game and a separate module containing its word choices. The game selects a word at random, reveals correctly guessed letters, and draws a hangman for incorrect guesses.

## `main.py`: game logic

- `from words_list import words` imports the word collection from the neighboring Python file.
- `hangman_art` maps the number of incorrect guesses to the corresponding drawing stage. The game allows six incorrect guesses.
- `display_man()`, `display_hint()`, and `display_answer()` print the drawing, the currently revealed letters, and the answer when the game ends.
- `main()` selects a random word, creates an underscore for each letter, and tracks previous guesses in a set.
- The game accepts one alphabetic character per turn, converts it to lowercase, and rejects invalid or repeated guesses.
- Correct guesses reveal every matching position using `enumerate()`. The player wins when no underscores remain.
- Incorrect guesses advance the drawing. After six incorrect guesses, the game ends and reveals the word.
- The `if __name__ == "__main__":` guard starts the game when `main.py` is run directly.

## `words_list.py`: available words

- `words` is a tuple of lowercase words used by the game.
- It includes general vocabulary such as foods, animals, sports, instruments, colors, and months.
- Keeping the words in a separate module makes the game logic easier to read and the word collection easier to update.

## Run the game

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. Enter one letter at a time in the integrated terminal.

## Further reading

- [Python documentation: `random.choice()`](https://docs.python.org/3/library/random.html#random.choice)
- [Python documentation: sets](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset)
- [Python documentation: `enumerate()`](https://docs.python.org/3/library/functions.html#enumerate)
- [Python documentation: string methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
