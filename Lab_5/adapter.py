class Speedometer:
    def get_speed(self):
        pass

class AmericanSpeedometer:
    def get_mph(self):
        return 60

class SpeedometerAdapter(Speedometer):
    def __init__(self, speedometer):
        self.speedometer = speedometer

    def get_speed(self):
        return round(self.speedometer.get_mph() * 1.60934, 2)

american = AmericanSpeedometer()
adapter = SpeedometerAdapter(american)

print(american.get_mph(), "mph")
print(adapter.get_speed(), "km/h")