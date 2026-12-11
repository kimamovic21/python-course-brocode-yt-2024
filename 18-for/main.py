print("Counting 1 to 9:")
for x in range(1, 10):
    print(x)
print("Done!\n")

print("Countdown from 10 to 1:")
for x in reversed(range(1, 11)):
    print(x)
print("Blastoff!\n")

print("Odd numbers 1 to 9:")
for x in range(1, 11, 2):
    print(x)
print("Done!\n")

print("Each character in credit card:")
credit_card = "1234-5678-9012-3456"
for x in credit_card:
    print(x, end=" ")
print("\n")

print("Numbers 1-10, skipping 5:")
for x in range(1, 11):
    if x == 5:
        continue
    print(x)
print("Done!")
