class Engine:
    def start(self):
        pass

class PetrolEngine(Engine):
    def start(self):
        return "Petrol engine"

class ElectricEngine(Engine):
    def start(self):
        return "Electric engine"

class Car:
    def __init__(self, engine):
        self.engine = engine

    def drive(self):
        pass

class Sedan(Car):
    def drive(self):
        print("Sedan:", self.engine.start())

class SUV(Car):
    def drive(self):
        print("SUV:", self.engine.start())

car1 = Sedan(PetrolEngine())
car2 = Sedan(ElectricEngine())
car3 = SUV(PetrolEngine())
car4 = SUV(ElectricEngine())

car1.drive()
car2.drive()
car3.drive()
car4.drive()