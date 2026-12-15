# 43 - Credit Card Validator

This lesson demonstrates the Luhn checksum, a formula used to detect common errors in numeric identifiers such as payment card numbers. The program also masks most digits when displaying the input.

> **Educational use only:** This script does not check whether a payment card exists, is active, or can be used for a transaction. It performs only a length check, a checksum, and a simplified prefix-based card type guess. Do not enter real payment card details; use synthetic test values only.

## `main.py`: validating and masking input

- `validate_card()` removes spaces and hyphens, then checks that the remaining characters are digits and that the number is 13–19 digits long.
- `get_card_type()` guesses a card type from a few common prefixes. Its prefix rules are intentionally simplified and do not cover every valid card number range.
- The Luhn check separates the last digit, doubles alternating digits moving from the right, subtracts 9 from doubled values above 9, and checks whether the total is divisible by 10.
- `mask_card_number()` displays the first four and last four digits when the input is long enough.
- The input loop reports the result and continues until the user enters `quit`.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to save and run it using the configured shortcut. Enter only synthetic test values in the integrated terminal, or enter `quit` to exit.

## Further reading

- [Wikipedia: Luhn algorithm](https://en.wikipedia.org/wiki/Luhn_algorithm)
- [PCI Security Standards Council: PCI DSS](https://www.pcisecuritystandards.org/standards/pci-dss/)
- [Python documentation: string methods](https://docs.python.org/3/library/stdtypes.html#string-methods)