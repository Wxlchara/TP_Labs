from building import Building
from moveable import Moveable

class MobileHouse(Building, Moveable):
    def move(self, x, y):
        self._x = x
        self._y = y