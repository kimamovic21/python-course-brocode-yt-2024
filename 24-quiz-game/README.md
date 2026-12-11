# 24 - Quiz Game

This folder contains two versions of a multiple-choice quiz. Both use tuples to store questions, answer options, and correct answers.

## `main.py`

- `questions`, `options`, and `answers` hold the quiz content. Corresponding questions, option groups, and correct letters share the same index.
- `zip(questions, options)` pairs each question with its answer choices. The loop prints them and asks the player for a guess.
- The guess is converted to uppercase before it is compared with the correct answer, so lowercase letters also work. This version accepts any input but counts only exact correct-letter matches as correct.
- `guesses` stores the player's responses, and `score` counts correct answers. At the end, the program prints the score out of the number of questions.

## `practice.py`

This version expands the quiz with input validation and feedback after every question:

- `zip(questions, answers, options)` iterates over each question, its correct answer, and its choices together.
- A `while` loop keeps asking until the player enters `A`, `B`, `C`, or `D`. Input is converted to uppercase first.
- The program immediately reports whether the answer is correct and shows the correct letter for a wrong answer.
- It stores the selected answers and prints both the player's answers and the answer key at the end.

## Run a quiz

Open either `main.py` or `practice.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Answer the questions in the integrated terminal.

## Further reading

- [Python tutorial: tuples and sequences](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences)
- [Python documentation: `zip()`](https://docs.python.org/3/library/functions.html#zip)
- [Python tutorial: `while` statements](https://docs.python.org/3/tutorial/controlflow.html#while-statements)