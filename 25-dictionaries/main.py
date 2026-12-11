capitals = {
    "USA": "Washington D.C",
    "China": "Beijing",
    "India": "New Delhi",
    "Canada": "Ottawa",
    "Russia": "Moscow",
}

capitals.update({"Germany": "Berlin"})

print(capitals.get("Germany"))  # Output: Berlin
