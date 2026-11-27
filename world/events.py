import random
from characters.monster import monster
from characters.boss import boss
from equipment.items import potion, attack_boost, defense_boost
from equipment.weapon import weapon
from game.combat import combat

# generer les monstres
def generate_monster():
  monsters = [
        monster("Goblin", 50, 12, 5, 1, 25),
        monster("Wolf", 60, 15, 6, 2, 40),
        monster("Orc", 80, 20, 8, 3, 50),
        monster("Skeleton", 100, 25, 10, 4, 75)
    ]

  return random.choice(monsters)
#Generate a random item
def generate_item():

    items = [
        potion("Health Potion", 30),
        potion("Large Health Potion", 50),
        attack_boost("Attack Boost", 10),
        defense_boost("Defense Boost", 5)
    ]

    return random.choice(items)

#Generate a random weapon
def generate_weapon():

    weapons = [
        weapon("Sword", 15),
        weapon("Axe", 25),
        weapon("Legendary Sword", 40)
    ]

    return random.choice(weapons)

def random_event(player, game_map):

    current_cell = game_map.grid[
        game_map.player_row
    ][game_map.player_col]

    # Starting position
    if current_cell == "S":
        print("You are at the starting position.")
        return "continue"

    # Boss location
    if current_cell == "B":
        print("You found the final boss!")

        final_boss = boss("Dragon", 300, 40, 25, 10, 500)

        result = combat(player, final_boss)

        if result == "victory":
            return "win"

        elif result == "defeat":
            return "defeat"

        else:
            return "escape"
    # Random event
    event = random.randint(1, 100)

    if event <= 40:

        enemy = generate_monster()

        print("You encountered a", enemy.name)

        return combat(player, enemy)

    elif event <= 70:

        found_item = generate_item()

        print("You found:", found_item.name)

        player.add_item(found_item)

    elif event <= 90:

        found_weapon = generate_weapon()

        print("You found:", found_weapon.name)

        player.add_weapon(found_weapon)

    else:

        print("Nothing happens. Keep exploring!")

    return "continue"
