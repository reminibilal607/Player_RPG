import random

from characters.monster import monster
from equipment.weapon import weapon
from equipment.items import potion, attack_boost, defense_boost


class Encounter:

    def check_encounter(self):

        chance = random.random()

        if chance < 0.30:
            return "monster", self.generate_monster()

        elif chance < 0.45:
            return "weapon", self.generate_weapon()

        elif chance < 0.60:
            return "item", self.generate_item()

        return "nothing", None

    def generate_monster(self):

        monsters = [
            monster("Goblin", 50, 12, 5, 1, 25),
            monster("Wolf", 70, 15, 8, 2, 40),
            monster("Orc", 90, 20, 10, 3, 60),
            monster("Skeleton", 80, 18, 8, 2, 50)
        ]

        return random.choice(monsters)

    def generate_weapon(self):

        weapons = [
            weapon("Sword", 15),
            weapon("Axe", 25),
            weapon("Legendary Sword", 40)
        ]

        return random.choices(
            weapons, weights=[60, 30, 10], k=1
        )[0]

    def generate_item(self):

        items = [
            potion("Health Potion", 30),
            potion("Greater Health Potion", 50),
            attack_boost("Attack Boost", 5),
            defense_boost("Defense Boost", 3)
        ]

        return random.choice(items)