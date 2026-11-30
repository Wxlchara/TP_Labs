class DrivingStrategy:
    def drive(self):
        pass

class EcoMode(DrivingStrategy):
    def drive(self):
        return "Driving in Eco mode"

class SportMode(DrivingStrategy):
    def drive(self):
        return "Driving in Sport mode"

class Car:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def drive(self):
        print(self.strategy.drive())

car = Car(EcoMode())
car.drive()

car.set_strategy(SportMode())
car.drive()