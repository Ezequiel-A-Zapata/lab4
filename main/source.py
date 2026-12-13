from strategy import Character, SwordAttack, BowAttack, MagicAttack
from chain_of_responsability import Soldier, Captain, General
from iterator import Army


print("Strategy")

character = Character(SwordAttack())
print(character.attack())

character.set_strategy(BowAttack())
print(character.attack())

character.set_strategy(MagicAttack())
print(character.attack())


print("\nChain of Responsability")

general = General()
captain = Captain(general)
soldier = Soldier(captain)

for amount in [3, 15, 50, 150]:
    print("Количество солдат:", amount)
    print(soldier.handle(amount))


print("\nIterator")

army = Army()

army.add_unit("Лучник")
army.add_unit("Воин")
army.add_unit("Маг")
army.add_unit("Рыцарь")

print("Юниты армии:")

for unit in army:
    print(unit)