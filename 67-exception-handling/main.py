try:
    number = int(input("Enter a number: "))
    print(1 / number)
except ZeroDivisionError:
    print("Cannot divide by zero.")
except ValueError:
    print("Please enter a valid integer.")
finally:
    print("Input handling finished.")
