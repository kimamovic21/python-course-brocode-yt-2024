def show_kwargs_details(**kwargs):
    print("Keys:")
    for key in kwargs.keys():
        print(f"  {key}")

    print("\nValues:")
    for value in kwargs.values():
        print(f"  {value}")

    print("\nKey-Value Pairs:")
    for key, value in kwargs.items():
        print(f"  {key} -> {value}")


show_kwargs_details(name="Alice", age=30, city="Toronto", country="Canada")
