class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True

    def eat(self):
        return f"{self.name} is eating."

    def sleep(self):
        return f"{self.name} is sleeping."


class Dog(Animal):
    pass


class Cat(Animal):
    pass


class Mouse(Animal):
    pass


dog = Dog("Scooby")
cat = Cat("Garfield")
mouse = Mouse("Jerry")

print(dog.name)
print(dog.is_alive)
print(dog.eat())
print(cat.sleep())
