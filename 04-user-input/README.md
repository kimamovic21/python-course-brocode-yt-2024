# 04 - User Input

This lesson shows how to collect text and numbers from the user with Python's built-in `input()` function. Run any of the examples in a terminal and enter a response when prompted.

## `main.py`: name and age

The program asks for a name and stores the response in `name`. It then asks for an age and converts the response to an integer with `int()`. The final two f-strings include the entered name and age in the output.

`input()` always returns a string. Converting the age is necessary here because the example treats it as a whole number. Enter a valid integer, such as `20`.

## `area.py`: rectangle area

This example asks for a rectangle's length and width. `float()` converts both responses to numbers that can include a decimal part, and multiplying them calculates the area. The result is displayed in square centimeters.

## `shopping.py`: purchase total

The program asks for an item name, its price, and the quantity to buy. It converts the price to a floating-point number and the quantity to an integer, multiplies them to calculate the total, and prints the purchase details. The total is formatted to one decimal place with `.1f`.

## Further reading

- [Python documentation: `input()`](https://docs.python.org/3/library/functions.html#input)
- [Python tutorial: reading and writing files and formatting output](https://docs.python.org/3/tutorial/inputoutput.html)
- [Python documentation: `int()` and `float()`](https://docs.python.org/3/library/functions.html#int)