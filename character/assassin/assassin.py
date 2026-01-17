from ..character import Character

class Assassin(Character):
    def __init__(self, name, hp, stealth=30):
        super().__init__(name, hp)
        self.stealth = stealth

    def attack(self, other):
        print(f"{self.name} sneak attacks {other.name}.")

    def __str__(self):
        parent_str = super().__str__()
        return f"{parent_str} {self.name} starts with {self.stealth}% stealth."
    