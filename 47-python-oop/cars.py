class Car:
    def __init__(self, make, model, year, color):
        self.make = make
        self.model = model
        self.year = year
        self.color = color
        self.mileage = 0
        self.for_sale = False

    def drive(self):
        print(f"The {self.make} is driving.")

    def stop(self):
        print(f"The {self.make} has stopped.")

    def left_turn(self):
        print(f"The {self.make} is turning left.")

    def right_turn(self):
        print(f"The {self.make} is turning right.")

    def park(self):
        print(f"The {self.make} is parked.")


car = Car("Toyota", "Camry", 2020, "Blue")
print(f"{car.year} {car.make} {car.model}")
car.drive()
car.park()
