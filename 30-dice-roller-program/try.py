import random

dice_art = {
    1: ("┌─────────┐", "│         │", "│    ●    │", "│         │", "└─────────┘"),
    2: ("┌─────────┐", "│  ●      │", "│         │", "│      ●  │", "└─────────┘"),
    3: ("┌─────────┐", "│  ●      │", "│    ●    │", "│      ●  │", "└─────────┘"),
    4: ("┌─────────┐", "│  ●   ●  │", "│         │", "│  ●   ●  │", "└─────────┘"),
    5: ("┌─────────┐", "│  ●   ●  │", "│    ●    │", "│  ●   ●  │", "└─────────┘"),
    6: ("┌─────────┐", "│  ●   ●  │", "│  ●   ●  │", "│  ●   ●  │", "└─────────┘"),
}


def roll_dice(number_of_dice_to_roll):
    results = []

    for _ in range(number_of_dice_to_roll):
        results.append(random.randint(1, 6))

    print(f"Results: {results}")
    print(f"Total: {sum(results)}")

    for result in results:
        for line in dice_art[result]:
            print(line)


def main():
    while True:
        num_of_dice = input(
            "Enter the number of dice to roll (1-6, or 'q' to quit): "
        ).strip()

        if num_of_dice.lower() in ("q", "quit"):
            print("Thanks for playing!")
            break

        try:
            num_of_dice = int(num_of_dice)
        except ValueError:
            print("Please enter a whole number from 1 to 6, or 'q' to quit.")
            continue

        if 1 <= num_of_dice <= 6:
            roll_dice(num_of_dice)
        else:
            print("Please enter a whole number from 1 to 6, or 'q' to quit.")


if __name__ == "__main__":
    main()
