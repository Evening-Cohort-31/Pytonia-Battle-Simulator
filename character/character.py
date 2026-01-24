import random
from .character_classes import (
    Barbarian,
    Bard,
    Cleric,
    Druid,
    Fighter,
    Monk,
    Paladin,
    Ranger,
    Rogue,
    Sorcerer,
    Warlock,
    Wizard,
)


class Character:
    def __init__(self):
        self.name = ""
        self.chr_class = None
        self.hp = 100
        # Max Hit Die Plus Con To Start
        # Max + (Lvl(Avg))/(HitDieRoll each level) + CON Bonus x 2
        self.ac = 10
        # Plus Dex Mod + Shield (2) + Armor
        self.str = 0
        self.dex = 0
        self.con = 0
        self.int = 0
        self.wis = 0
        self.cha = 0

    def attack(self, other):
        pass

    def __take_damage__(self):
        pass

    def __get_ac__(self):
        pass

    def roll_stats(self):
        points = []
        for _ in range(6):
            rolls = []
            for _ in range(4):
                rolls.append(random.randint(1, 6))
            rolls.remove(min(rolls))
            points.append(sum(rolls))

        stat_recs = {
            "barbarian": ["strength"],
            "bard": ["charisma"],
            "cleric": ["wisdom"],
            "druid": ["wisdom"],
            "fighter": ["strength", "dexterity"],
            "monk": ["dexterity"],
            "paladin": ["strength"],
            "ranger": ["dexterity"],
            "rogue": ["dexterity"],
            "sorcerer": ["charisma"],
            "warlock": ["charisma"],
            "wizard": ["intelligence"],
        }

        stat_dict = {
            "strength": self.str,
            "dexterity": self.dex,
            "constitution": self.con,
            "intelligence": self.int,
            "wisdom": self.wis,
            "charisma": self.cha
        }
        print("Now it's time to roll your stats!")
        print("Your points to spend are:")
        print(", ".join(str(n) for n in points))

        print(f"As a {self.chr_class.character_class} it's recommended that you assign your highest score to {' or '.join(stat_recs[self.chr_class.character_class])}")
        print("But the choice is up to you!")

        valid_options = ["strength", "dexterity", "constitution", "intelligence", "wisdom", "charisma"]

        while len(points) > 0:
            while True:
                choice = input(f"Your current highest score is {max(points)}. Which ability? {', '.join(valid_options)}: ").lower()
                if choice in valid_options:
                    stat_dict[choice] = max(points)
                    points.remove(max(points))
                    valid_options.remove(choice)
                    break
                print("Invalid choice, please try again.")  # Only prints on invalid input

    def roll_character(self):
        while True:
            self.name = input("What is your character's name?")
            valid_options = ["yes", "no"]
            while True:
                confirmation = input(f"Your name is {self.name}? (Yes/No)").lower()
                if confirmation in valid_options:
                    break
                print("Please type either 'Yes', or 'No'.")
            if confirmation == "yes":
                break
        while True:
            print("Which class would you like your character to be?")
            cls_names = list(character_classes.keys())
            print(', '.join(cls_names))
            choice = input()
            if choice.lower() in cls_names:
                break
            print("Invalid class, please try again.")
        self.chr_class = character_classes[choice.lower()]
        self.roll_stats()


character_classes = {
    "barbarian": Barbarian(),
    "bard": Bard(),
    "cleric": Cleric(),
    "druid": Druid(),
    "fighter": Fighter(),
    "monk": Monk(),
    "paladin": Paladin(),
    "ranger": Ranger(),
    "rogue": Rogue(),
    "sorcerer": Sorcerer(),
    "warlock": Warlock(),
    "wizard": Wizard(),
}
