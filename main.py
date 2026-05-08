class GameCharacter:
    def __init__(self, name, health, level, power):
        self.name = name
        self._health = health
        self._level = level
        self.__power = power

    def attack(self):
        print(self._health - 10)

    def heal(self, x):
        self._health += x

    def level_up(self):
        self._level += 2


g1 = GameCharacter("Jemfur", 90, 0, 10)
g1.attack()
g1.heal(10)
g1.level_up()
