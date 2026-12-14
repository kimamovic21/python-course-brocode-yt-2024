def print_address(**kwargs):
    print(type(kwargs))
    for key, value in kwargs.items():
        print(f"{key}: {value}")


print_address(street="Front Street", city="Toronto", state="Ontario", zip="M5V3A4")
print_address(name="John Doe", street="Main Street", city="New York")
