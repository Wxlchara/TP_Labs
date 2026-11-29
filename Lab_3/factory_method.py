class Car:
    brand = ""

    def show(self):
        print(self.brand)

class BMW(Car):
    brand = "BMW"

class Mercedes(Car):
    brand = "Mercedes-Benz"

class CarFactory:
    def create_car(self):
        pass

    def produce(self):
        car = self.create_car()
        car.show()

class BMWFactory(CarFactory):
    def create_car(self):
        return BMW()

class MercedesFactory(CarFactory):
    def create_car(self):
        return Mercedes()

factory = BMWFactory()
factory.produce()

factory = MercedesFactory()
factory.produce()