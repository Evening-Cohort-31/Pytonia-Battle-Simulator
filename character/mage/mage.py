from ..character import Character

class Mage(Character):
    def __init__(self, name, hp, mana=150):
        super().__init__(name, hp)
        self.mana = mana

    def attack(self, other):
        self.mana -= 20
        print(f"{self.name} uses mana to cast a spell on {other.name}. {self.name} has {self.mana} remaining mana.")

    def __str__(self):
        parent_str = super().__str__()
        return f"{parent_str} {self.name} starts with {self.mana} mana."
    