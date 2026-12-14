def hello(greeting, title, first, last):
    print(f"{greeting} {title} {first} {last}")


hello("Hello", "Mr", "Spongebob", "Squarepants")
hello("Hello", "Mr", first="Spongebob", last="Squarepants")
hello(last="Squarepants", first="Spongebob", greeting="Hi", title="Mr")
hello(greeting="Good morning", title="Dr", first="Jane", last="Smith")
