class Character:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp
    
    def attack(self, other):
        print(f"{self.name} attacks {other.name}")

    def __str__(self):
        return f"{self.name} has {self.hp} HP."
    