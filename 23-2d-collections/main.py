fruits = ["apple", "banana", "cherry"]
vegetables = ["carrot", "lettuce", "onion"]
meats = ["beef", "chicken", "lamb"]

groceries = [fruits, vegetables, meats]

print(groceries[0][1])
print(groceries[1][0])
print(groceries[2][2])
print(groceries[1][1])

groceries[0][1] = "blueberry"

print(groceries[0])

for collection in groceries:
    for food in collection:
        print(food, end="")
        print()
    print()
