from character import Character, Mage, Archer, Assassin

opm = Character("Saitama", 999999999999)
leg = Archer("Legolas", 5000, 80)
gand = Mage("Gandalf", 10000, 3000)
ash = Assassin("Ashraful", 7777, 99)
aloy = Archer("Aloy", 3000, 100)


# print(opm)
# print(leg)
# print(gand)
# print(ash)
# print(aloy)

repr(opm)
repr(leg)

# opm.attack(gand)
# leg.attack(aloy)
# gand.attack(ash)
# ash.attack(leg)
# aloy.attack(opm)
