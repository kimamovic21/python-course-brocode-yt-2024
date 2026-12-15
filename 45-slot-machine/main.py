import random


def spin_row():
    symbols = ["🍒", "🍋", "🍊", "🍉", "⭐", "🔔", "7️⃣"]

    return [random.choice(symbols) for _ in range(3)]


def calculate_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == "7️⃣":
            return bet * 10
        else:
            return bet * 5

    elif row[0] == row[1] or row[1] == row[2] or row[0] == row[2]:
        return bet * 2

    return 0


def main():
    balance = 100
    print("🎰 Welcome to the Python Slot Machine!")
    print(f"Starting balance: ${balance}")

    while balance > 0:
        print(f"\nYour balance: ${balance}")
        bet = input("Enter bet amount (0 to quit): ")

        if not bet.isdigit():
            print("Please enter a number.")
            continue

        bet = int(bet)

        if bet == 0:
            print("Thanks for playing! Goodbye.")
            break

        if bet > balance or bet < 0:
            print("Invalid bet amount.")
            continue

        balance -= bet

        row = spin_row()
        print("Spinning...")

        print(" | ".join(row))

        payout = calculate_payout(row, bet)

        if payout > 0:
            balance += payout
            print(f"🎉 You won ${payout}!")
        else:
            print("No win this time.")

    print("\nGame over! Final balance:", balance)


if __name__ == "__main__":
    main()
