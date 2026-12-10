# 09 - Temperature Conversion

This program converts a temperature between Fahrenheit and Celsius.

## How `main.py` works

1. The program asks which temperature unit to convert from: `F` for Fahrenheit or `C` for Celsius.
2. It asks for the temperature and converts the response to a floating-point number with `float()`, so decimal values are accepted.
3. If the unit is `F` or `f`, the program converts Fahrenheit to Celsius with `(temperature - 32) * 5 / 9`.
4. If the unit is `C` or `c`, it converts Celsius to Fahrenheit with `(temperature * 9 / 5) + 32`.
5. The result is displayed to two decimal places. Any other unit produces an invalid-unit message.

## Run the converter

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Enter `F` or `C`, then the temperature, in the integrated terminal.

For example, enter `F` and `32` to convert the freezing point of water to Celsius.

## Further reading

- [NIST: SI units - temperature](https://www.nist.gov/pml/owm/si-units-temperature)
- [Python documentation: `input()`](https://docs.python.org/3/library/functions.html#input)
- [Python documentation: `float()`](https://docs.python.org/3/library/functions.html#float)
- [Python tutorial: formatted string literals](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals)
