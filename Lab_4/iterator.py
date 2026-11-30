class Iterator:
    def has_next(self):
        pass

    def next(self):
        pass

class CarIterator(Iterator):
    def __init__(self, cars):
        self.cars = cars
        self.position = 0

    def has_next(self):
        return self.position < len(self.cars)

    def next(self):
        if self.has_next():
            car = self.cars[self.position]
            self.position += 1
            return car
        pass

cars = ["BMW M3", "BMW M4", "BMW M5"]
iterator = CarIterator(cars)

while iterator.has_next():
    print(iterator.next())