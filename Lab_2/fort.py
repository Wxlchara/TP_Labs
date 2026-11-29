from building import Building
from attacker import Attacker

class Fort(Building, Attacker):
    def __init__(self, object_id, name, x, y, damage, built=False):
        super().__init__(object_id, name, x, y, built)
        self._damage = damage

    def attack(self, unit):
        unit.receiveDamage(self._damage)