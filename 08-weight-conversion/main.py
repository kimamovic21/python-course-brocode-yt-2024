weight = float(input("Enter your weight: "))

unit = str(input("Enter L for Lbs and K for Kgs: "))

kg_to_lb_factor = 1000 / 453.6

print(f"kg_to_lb_factor: {kg_to_lb_factor}")

if unit.upper() == "L":
    weight = float(weight / kg_to_lb_factor)
    unit = "Kgs"
    print(f"Your weight in Kgs: {weight:.2f}")
elif unit.upper() == "K":
    weight = float(weight * kg_to_lb_factor)
    unit = "Lbs"
    print(f"Your weight in Lbs: {weight:.2f}")
else:
    print("You have entered invalid unit for weight")
