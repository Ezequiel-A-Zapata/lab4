from abc import ABC, abstractmethod


class AttackStrategy(ABC):
    @abstractmethod
    def attack(self):
        pass


class SwordAttack(AttackStrategy):
    def attack(self):
        return "Атака мечом"


class BowAttack(AttackStrategy):
    def attack(self):
        return "Атака из лука"


class MagicAttack(AttackStrategy):
    def attack(self):
        return "Магическая атака"


class Character:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def attack(self):
        return self.strategy.attack()