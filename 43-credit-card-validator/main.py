def validate_card(card_number):
    card_number = card_number.replace(" ", "").replace("-", "")

    if not card_number.isdigit():
        return False, "Card number must contain only digits", None

    if len(card_number) < 13 or len(card_number) > 19:
        return False, "Card number must be between 13 and 19 digits", None

    card_type = get_card_type(card_number)
    check_digit = int(card_number[-1])
    digits = [int(digit) for digit in card_number[:-1]]
    digits.reverse()

    for i in range(1, len(digits), 2):
        digits[i] *= 2
        if digits[i] > 9:
            digits[i] -= 9

    total = sum(digits) + check_digit

    if total % 10 == 0:
        return True, "Valid card number", card_type
    else:
        return False, "Invalid card number (failed Luhn check)", card_type


def get_card_type(card_number):
    if card_number.startswith("4"):
        return "Visa"
    elif card_number.startswith(("51", "52", "53", "54", "55")):
        return "Mastercard"
    elif card_number.startswith(("34", "37")):
        return "American Express"
    elif card_number.startswith("6"):
        return "Discover"
    else:
        return "Unknown"


def mask_card_number(card_number):
    card_number = card_number.replace(" ", "").replace("-", "")
    if len(card_number) >= 8:
        return f"{card_number[:4]} {'*' * (len(card_number) - 8)} {card_number[-4:]}"
    return card_number


print("💳 Credit Card Validator")
print("=" * 50)
print("Using Luhn Algorithm (Mod 10)\n")

while True:
    card = input("Enter card number (or 'quit' to exit): ").strip()

    if card.lower() == "quit":
        print("\nThank you for using Credit Card Validator!")
        break

    if not card:
        print("❌ Please enter a card number\n")
        continue

    is_valid, message, card_type = validate_card(card)

    print("\n" + "=" * 50)
    print(f"Card Number: {mask_card_number(card)}")

    if card_type:
        print(f"Card Type:   {card_type}")

    if is_valid:
        print(f"Status:      ✅ {message}")
    else:
        print(f"Status:      ❌ {message}")

    print("=" * 50 + "\n")
