foods: list = []
prices: list = []
total = 0

while True:
    food = input("Enter a food item (or 'q' to quit): ")

    if food.lower() == "q" or food.lower() == "quit":
        break

    price = float(input(f"Enter the price for {food}: $"))

    foods.append(food)
    prices.append(price)

print("\n" + "=" * 35)
print("   Kerim's Food Emporium")
print("=" * 35)

for i in range(len(foods)):
    print(f"{i + 1}. {foods[i]:<20} ${prices[i]:>6.2f}")
    total += prices[i]

print("=" * 35)
print(f"{'Total:':<21} ${total:>6.2f}")
print("=" * 35)
print("\nThank you for shopping!\n")
