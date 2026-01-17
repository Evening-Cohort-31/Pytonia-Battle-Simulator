from ..character import Character

class Archer(Character):
    def __init__(self, name, hp, arrow_count):
        super().__init__(name, hp)
        self.arrow_count = arrow_count

    def attack(self, other):
        self.arrow_count -= 1
        print(f"{self.name} fires at {other.name}. {self.name} now has {self.arrow_count} arrows.")

    def __str__(self):
        parent_str = super().__str__()
        return f"{parent_str} {self.name} starts with {self.arrow_count} arrows."
    