# 29 - Rock Paper Scissors

This program lets you play Rock Paper Scissors against a computer that randomly chooses a move.

## How `main.py` works

- `options` contains the three valid moves.
- Each round, `random.choice(options)` selects the computer's move.
- The player's input is converted to lowercase. A validation loop asks again until it matches `rock`, `paper`, or `scissors`.
- The program checks for a tie, then checks the three winning combinations: rock beats scissors, paper beats rock, and scissors beats paper. Any other non-tie combination is a loss.
- The program asks whether to play again. Enter `yes` to start another round; any other response ends the game.

## Run the game

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Enter your move and replay choice in the integrated terminal.

## Further reading

- [Python documentation: `random.choice()`](https://docs.python.org/3/library/random.html#random.choice)
- [Python tutorial: `while` statements](https://docs.python.org/3/tutorial/controlflow.html#while-statements)
- [Python tutorial: `if` statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)