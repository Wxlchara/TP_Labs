from unit import Unit
from attacker import Attacker
from moveable import Moveable

class Archer(Unit, Attacker, Moveable):
    def __init__(self, object_id, name, x, y, hp, damage):
        super().__init__(object_id, name, x, y, hp)
        self._damage = damage

    def attack(self, unit):
        unit.receiveDamage(self._damage)

    def move(self, x, y):
        self._x = x
        self._y = y