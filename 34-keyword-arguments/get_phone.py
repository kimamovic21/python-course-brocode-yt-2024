def get_phone(country, area, first, last):
    return f"{country}-{area}-{first}-{last}"


phone_num = get_phone(country="+1", area="547", first="000", last="0000")

print(phone_num)
