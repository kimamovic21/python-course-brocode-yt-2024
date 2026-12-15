doubles = [number * 2 for number in range(1, 11)]
triples = [number * 3 for number in range(1, 11)]
quadruples = [number * 4 for number in range(1, 11)]
quintuples = [number * 5 for number in range(1, 11)]
evens = [number for number in range(1, 21) if number % 2 == 0]
labels = ["even" if number % 2 == 0 else "odd" for number in range(1, 11)]

print(doubles)
print(triples)
print(quadruples)
print(quintuples)
print(evens)
print(labels)
