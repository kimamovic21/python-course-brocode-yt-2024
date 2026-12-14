def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print("\n")
    if "apt" in kwargs:
        print(
            f"{kwargs.get('apt')} - {kwargs.get('street_number')} {kwargs.get('street_name')}"
        )
    else:
        print(f"{kwargs.get('street_number')} {kwargs.get('street_name')}")
    print(f"{kwargs.get('city')} , {kwargs.get('state')} , {kwargs.get('postal_code')}")


shipping_label(
    "Dr",
    "Spongebob",
    "Squarepants",
    "III",
    street_number="123",
    street_name="Front St",
    apt="1301",
    city="Toronto",
    state="ON",
    postal_code="M5V3A4",
)
shipping_label(
    "Dr",
    "Spongebob",
    "Squarepants",
    street_number="123",
    street_name="Front St",
    city="Toronto",
    state="ON",
    postal_code="M5V3A4",
)
