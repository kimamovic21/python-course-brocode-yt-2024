unit = input("Enter the unit of temperature (F/C): ")

temp = float(input("Enter the temperature: "))

if unit == "F" or unit == "f":
    temp = (temp - 32) * 5.0 / 9.0
    print(f"The temperature in Celsius is: {temp:.2f} °C")
elif unit == "C" or unit == "c":
    temp = (temp * 9.0 / 5.0) + 32
    print(f"The temperature in Fahrenheit is: {temp:.2f} °F")
else:
    print(f"Invalid unit: {unit}. Please enter F or C.")
