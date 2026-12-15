numbers = [1, -2, 3, -4, 5, -6, 7, -8, 9, -10, -11]

positive_nums = [num for num in numbers if num > 0]
negative_nums = [num for num in numbers if num < 0]
even_nums = [num for num in numbers if num % 2 == 0]
odd_nums = [num for num in numbers if num % 2 != 0]
print(f"positive number: {positive_nums}")
print(f"negative number: {negative_nums}")
print(f"even number: {even_nums}")
print(f"odd number: {odd_nums}")
