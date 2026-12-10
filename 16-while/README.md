# 16 - While Loops

This folder contains three examples of `while` loops. A `while` loop repeats its indented block as long as its condition is true.

## `num.py`: validate a number

The program asks for a number and keeps prompting while the value is less than 1 or greater than 10. When the input is within the range, it prints the value. Enter a whole number; non-numeric input cannot be converted with `int()`.

## `age.py`: repeat until an age is 18 or older

The program asks for an age and prints `You are a minor` while the age is below 18. It prompts again after each message and stops when the entered age is 18 or higher. Enter a whole number.

## `food.py`: quit with a sentinel value

The program asks for a favorite food and repeats the question while the response is not exactly `q`. It prints the response each time through the loop. Enter lowercase `q` to stop; other capitalization does not match the exit condition.

## Run an example

Open the desired `.py` file in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Enter responses in the integrated terminal when prompted.

## Further reading

- [Python tutorial: `while` statements](https://docs.python.org/3/tutorial/controlflow.html#while-statements)
- [Python language reference: `while` statements](https://docs.python.org/3/reference/compound_stmts.html#the-while-statement)
- [Python documentation: `input()` and type conversion](https://docs.python.org/3/library/functions.html#input)