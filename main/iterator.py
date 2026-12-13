class ArmyIterator:
    def __init__(self, units):
        self._units = units
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._units):
            raise StopIteration

        unit = self._units[self._index]
        self._index += 1
        return unit


class Army:
    def __init__(self):
        self._units = []

    def add_unit(self, unit):
        self._units.append(unit)

    def __iter__(self):
        return ArmyIterator(self._units)