def net_price(price, tax_rate=0.08, discount=0):
    final_price = price + (price * tax_rate) - discount
    return final_price


print(net_price(500))
print(net_price(500, 0.1))
print(net_price(500, 0.08, 50))
