fruits = {
    "apple",
    "banana",
    "cherry",
    "dragon fruit",
    "elderberry",
    "fig",
    "grape",
    "honeydew",
}


print("Original set:")
for fruit in fruits:
    print(fruit)

fruits.add("kiwi")
print("\nAfter adding kiwi:")
print(fruits)

fruits.remove("banana")
print("\nAfter removing banana:")
print(fruits)
