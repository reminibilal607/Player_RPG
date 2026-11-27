import json
from characters.player import player
from equipment.weapon import weapon
from equipment.items import potion, attack_boost, defense_boost
from world.game_map import Map


def save_game(player, game_map):

    data = {
        "name": player.name,
        "hp": player.hp,
        "max_hp": player.max_hp,
        "attack": player.attack,
        "defense": player.defense,
        "level": player.level,
        "xp": player.xp,
        "xp_required": player.xp_required,

        "inventory": [
            {
                "type": type(item).__name__,
                "name": item.name,
                "value": item.value
            }
            for item in player.inventory
        ],

        "weapons": [
            {
                "name": w.name,
                "damage": w.damage
            }
            for w in player.weapons
        ],

        "equipped_weapon": player.weapons.index(
            player.equipped_weapon
        ),

        "player_row": game_map.player_row,
        "player_col": game_map.player_col
    }

    with open("save.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Game saved successfully!")


def load_game():

    try:
        with open("save.json", "r") as file:
            data = json.load(file)

    except FileNotFoundError:
        print("No saved game found!")
        return None, None

    except json.JSONDecodeError:
        print("The save file is corrupted!")
        return None, None

    P1 = player(
        data["name"],
        data["hp"],
        data["attack"],
        data["defense"],
        data["level"]
    )

    P1.max_hp = data["max_hp"]
    P1.xp = data["xp"]
    P1.xp_required = data["xp_required"]

    P1.inventory = []

    for item_data in data["inventory"]:

        if item_data["type"] == "potion":
            P1.add_item(
                potion(item_data["name"], item_data["value"])
            )

        elif item_data["type"] == "attack_boost":
            P1.add_item(
                attack_boost(item_data["name"], item_data["value"])
            )

        elif item_data["type"] == "defense_boost":
            P1.add_item(
                defense_boost(item_data["name"], item_data["value"])
            )

    P1.weapons = []

    for w in data["weapons"]:
        P1.weapons.append(
            weapon(w["name"], w["damage"])
        )

    P1.equipped_weapon = P1.weapons[data["equipped_weapon"]]

    game_map = Map()

    game_map.player_row = data["player_row"]
    game_map.player_col = data["player_col"]

    print("Game loaded successfully!")
    print("Welcome back,", P1.name)

    return P1, game_map