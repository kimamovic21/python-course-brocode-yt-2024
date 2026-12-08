# 03 - Type Casting

This lesson demonstrates how Python values can be converted from one data type to another. The examples in `main.py` use `type()`, `float()`, `int()`, and `str()`.

## Checking types

The variables `name`, `age`, `is_student`, and `gpa` hold a string (`str`), integer (`int`), boolean (`bool`), and floating-point number (`float`). The `type()` calls display the type of each value. The annotations such as `age: int` document the expected type; they do not perform a conversion.

## Converting numbers

`float(age)` converts the integer `25` to the floating-point value `25.0`, which is then printed. `int(gpa)` converts `3.5` to `3`. Converting a floating-point number to an integer truncates the fractional part; it does not round to the nearest integer.

## Converting strings and numbers

`int(age_text)` converts the numeric string `"25"` to the integer `25`. `float(price_text)` converts `"19.99"` to the floating-point value `19.99`. These conversions require strings containing valid numeric values.

Finally, `str(age_from_text)` converts the integer to text so it can be joined with the other strings using `+` to create `message`.

## Further reading

- [Python documentation: built-in functions](https://docs.python.org/3/library/functions.html) — see `type()`, `int()`, `float()`, and `str()`.
- [Python documentation: built-in types](https://docs.python.org/3/library/stdtypes.html)