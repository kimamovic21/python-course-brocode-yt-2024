def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Division by zero is not allowed")
    return a / b


def calculate(operator, a, b):
    match operator:
        case "+":
            return add(a, b)
        case "-":
            return subtract(a, b)
        case "*":
            return multiply(a, b)
        case "/":
            return divide(a, b)
        case _:
            raise ValueError(f"Invalid operator: {operator}")


def main():
    try:
        operator = input("Enter operation (+, -, *, /): ").strip()
        a = float(input("Input value for a: "))
        b = float(input("Input value for b: "))
        result = calculate(operator, a, b)
        print(f"{a} {operator} {b} = {result}")
    except ValueError as error:
        print(f"Error: {error}")
    except Exception as error:
        print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()
