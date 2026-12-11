principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the rate of interest: "))
amortization = float(input("Enter the amortization period in years: "))
time = int(input("Enter the time in years: "))

while principal < 0 or rate < 0:
    print("Please enter a positive number")
    principal = float(input("Enter the principal amount: "))
    rate = float(input("Enter the rate of interest: "))

while amortization < 0:
    print("Please enter a positive number")
    amortization = float(input("Enter the amortization period in years: "))

while time <= 0:
    time = int(input("Enter time in years: "))
    if time <= 0:
        print("Time can't be less than or equal to zero")

print(f"Principal: ${principal:.2f}")
print(f"Rate: {rate}%")
print(f"Time: {time} years")
print(f"Amortization Period: {amortization} years")

total = principal * pow((1 + rate / 100), time)

print(f"\nTotal with interest after {time} years: ${total:.2f}")
print(f"Interest earned: ${total - principal:.2f}")
