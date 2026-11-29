from game_object import GameObject

class Building(GameObject):
    def __init__(self, object_id, name, x, y, built=False):
        super().__init__(object_id, name, x, y)
        self._built = built

    def isBuilt(self):
        return self._built