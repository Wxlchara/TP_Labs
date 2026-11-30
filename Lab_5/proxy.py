class Car:
    def start(self):
        pass

class RealCar(Car):
    def start(self):
        print("Engine started")

class CarProxy(Car):
    def __init__(self, has_key):
        self.car = RealCar()
        self.has_key = has_key

    def start(self):
        if self.has_key:
            self.car.start()
        else:
            print("Access denied")

car1 = CarProxy(False)
car2 = CarProxy(True)

car1.start()
car2.start()