# 17 - Compound Interest Calculator

This program calculates a final balance and the interest earned from a starting principal, an annual interest rate, and a number of years.

## How `main.py` works

1. The program asks for the principal, annual interest rate, amortization period, and number of years.
2. It repeats the principal and rate prompts while either value is negative. It also repeats the amortization prompt while that value is negative, and the time prompt while the number of years is zero or less.
3. It displays the entered values and calculates the final balance with:

   `total = principal * (1 + rate / 100) ** time`

   This applies the annual rate once for each year. For example, a principal of `$100`, a rate of `5%`, and a time of `2` years gives a final balance of `$110.25`.
4. It prints the final balance and subtracts the principal to show the interest earned.

The amortization period is currently only requested, validated, and displayed; it is not used in the calculation. The formula uses annual compounding based on `time`, regardless of the entered amortization period.

## Run the calculator

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured Python shortcut. You can also use the **Run Python File** button in the editor. Enter the requested values in the integrated terminal.

## Further reading

- [Investor.gov: Compound interest calculator](https://www.investor.gov/financial-tools-calculators/calculators/compound-interest-calculator)
- [Python documentation: `pow()`](https://docs.python.org/3/library/functions.html#pow)
- [Python documentation: `input()`](https://docs.python.org/3/library/functions.html#input)