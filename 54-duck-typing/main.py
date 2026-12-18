class Car:
    def start(self):
        print("The car starts.")


class Motorcycle:
    def start(self):
        print("The motorcycle starts.")


def start_vehicle(vehicle):
    vehicle.start()


car = Car()
motorcycle = Motorcycle()

start_vehicle(car)
start_vehicle(motorcycle)
