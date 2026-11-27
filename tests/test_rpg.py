from characters.player import player
from characters.monster import monster
from characters.boss import boss
from equipment.weapon import weapon
from equipment.items import item, potion, attack_boost, defense_boost
from world.game_map import Map
from world.events import generate_monster, generate_item, generate_weapon, random_event
from game.combat import combat


def run_tests():
    # ==========================================
    # RPG PROJECT - TESTING
    # ==========================================

    # TEST 1 - Character and Player
    print("\n========== TEST 1: PLAYER ==========")

    P1 = player("Bob", 100, 20, 10, 1)
    P1.display_stats()

    assert P1.hp == 100
    assert P1.attack == 20
    assert P1.defense == 10
    assert P1.level == 1
    assert P1.xp == 0

    print("TEST 1 PASSED")


    # TEST 2 - Monster
    print("\n========== TEST 2: MONSTER ==========")

    m1 = monster("Goblin", 50, 12, 5, 1, 25)
    m1.display_stats()

    assert m1.hp == 50
    assert m1.xp_reward == 25
    assert m1.is_alive() == True

    print("TEST 2 PASSED")


    # TEST 3 - Boss
    print("\n========== TEST 3: BOSS ==========")

    b1 = boss("Dragon", 300, 40, 25, 10, 500)
    b1.display_stats()

    assert b1.hp == 300
    assert b1.level == 10
    assert b1.xp_reward == 500

    print("TEST 3 PASSED")


    # TEST 4 - Weapons
    print("\n========== TEST 4: WEAPONS ==========")

    w1 = weapon("Knife", 5)
    w2 = weapon("Sword", 15)
    w3 = weapon("Axe", 25)
    w4 = weapon("Legendary Sword", 40)

    for w in [w1, w2, w3, w4]:
        w.display_stats()

    assert w1.damage == 5
    assert w2.damage == 15
    assert w3.damage == 25
    assert w4.damage == 40

    print("TEST 4 PASSED")


    # TEST 5 - Health Potion
    print("\n========== TEST 5: POTION ==========")

    P1 = player("Bob", 100, 20, 10, 1)
    i1 = potion("Health Potion", 30)

    P1.hp = 85

    print("HP before:", P1.hp)

    i1.use(P1)

    print("HP after:", P1.hp)

    assert P1.hp == 100

    print("TEST 5 PASSED")


    # TEST 6 - Attack and Defense Boosts
    print("\n========== TEST 6: BOOSTS ==========")

    P1 = player("Bob", 100, 20, 10, 1)

    i2 = attack_boost("Attack Boost", 10)
    i3 = defense_boost("Defense Boost", 5)

    i2.use(P1)
    i3.use(P1)

    assert P1.attack == 30
    assert P1.defense == 15

    print("TEST 6 PASSED")


    # TEST 7 - Inventory
    print("\n========== TEST 7: INVENTORY ==========")

    P1 = player("Bob", 100, 20, 10, 1)

    P1.add_item(potion("Health Potion", 30))
    P1.add_item(attack_boost("Attack Boost", 10))
    P1.add_item(defense_boost("Defense Boost", 5))

    P1.show_inventory()

    assert len(P1.inventory) == 3

    print("TEST 7 PASSED")


    # TEST 8 - Use an Item
    print("\n========== TEST 8: USE ITEM ==========")

    P1.hp = 60

    print("Inventory before:")
    P1.show_inventory()

    P1.use_item(0)

    print("HP:", P1.hp)

    print("Inventory after:")
    P1.show_inventory()

    assert P1.hp == 90
    assert len(P1.inventory) == 2

    print("TEST 8 PASSED")


    # TEST 9 - Damage Calculation
    print("\n========== TEST 9: DAMAGE ==========")

    P1 = player("Bob", 100, 20, 10, 1)
    m1 = monster("Goblin", 50, 12, 5, 1, 25)

    P1.attack_target(m1)
    m1.attack_target(P1)

    assert m1.hp == 30
    assert P1.hp == 98

    print("TEST 9 PASSED")


    # TEST 10 - Equip a Weapon
    print("\n========== TEST 10: EQUIP WEAPON ==========")

    P1 = player("Bob", 100, 20, 10, 1)
    m1 = monster("Goblin", 50, 12, 5, 1, 25)

    P1.add_weapon(weapon("Sword", 15))
    P1.equip_weapon(1)

    P1.attack_target(m1)

    assert P1.equipped_weapon.name == "Sword"
    assert m1.hp == 20

    print("TEST 10 PASSED")


    # TEST 11 - Is Alive
    print("\n========== TEST 11: IS ALIVE ==========")

    P1 = player("Bob", 100, 20, 10, 1)

    assert P1.is_alive() == True

    P1.hp = 0

    assert P1.is_alive() == False

    print("TEST 11 PASSED")


    # TEST 12 - Gain XP
    print("\n========== TEST 12: GAIN XP ==========")

    P1 = player("Bob", 100, 20, 10, 1)

    P1.gain_xp(25)

    assert P1.xp == 25
    assert P1.level == 1

    print("TEST 12 PASSED")


    # TEST 13 - Level Up
    print("\n========== TEST 13: LEVEL UP ==========")

    P1 = player("Bob", 100, 20, 10, 1)

    P1.gain_xp(100)

    assert P1.level == 2
    assert P1.xp == 0
    assert P1.max_hp == 120
    assert P1.hp == 120
    assert P1.attack == 25
    assert P1.defense == 13
    assert P1.xp_required == 200

    P1.display_stats()

    print("TEST 13 PASSED")


    # TEST 14 - Multiple Level Ups
    print("\n========== TEST 14: MULTIPLE LEVEL UPS ==========")

    P1 = player("Bob", 100, 20, 10, 1)

    P1.gain_xp(500)

    assert P1.level == 3
    assert P1.xp == 200
    assert P1.xp_required == 300
    assert P1.max_hp == 140
    assert P1.attack == 30
    assert P1.defense == 16

    P1.display_stats()

    print("TEST 14 PASSED")


    # Automatic tests completed
    print("\n======================================")
    print("ALL 14 AUTOMATIC TESTS PASSED!")
    print("======================================")


    # TEST 15 - Interactive Combat
    print("\n========== TEST 15: COMBAT ==========")

    P1 = player("Bob", 100, 20, 10, 1)
    m1 = monster("Goblin", 50, 12, 5, 1, 25)

    P1.hp = 85

    P1.add_item(potion("Health Potion", 30))
    P1.add_item(attack_boost("Attack Boost", 10))
    P1.add_item(defense_boost("Defense Boost", 5))

    print("\nStats before combat:")
    P1.display_stats()

    result = combat(P1, m1)

    print("\nCombat result:", result)

    print("\nStats after combat:")
    P1.display_stats()

    print("Monster HP:", m1.hp)

    # Check temporary boosts
    assert P1.attack == 20
    assert P1.defense == 10

    # Check combat result
    if result == "victory":
        assert m1.hp == 0
        assert P1.xp == 25

    elif result == "escape":
        assert P1.xp == 0

    elif result == "defeat":
        assert P1.hp == 0
        assert P1.xp == 0

    else:
        raise AssertionError("Invalid combat result")

    print("TEST 15 PASSED")

    print("\n======================================")
    print("ALL 15 TESTS PASSED!")
    print("======================================")
    print("\n========== TEST 16: MAP ==========")

    game_map = Map()

    game_map.display_map()

    assert game_map.rows == 5
    assert game_map.cols == 5
    assert game_map.grid[0][0] == "S"
    assert game_map.grid[4][4] == "B"
    assert game_map.player_row == 0
    assert game_map.player_col == 0

    print("TEST 16 PASSED")
    # TEST 17 - Player Movement
    print("\n========== TEST 17: MOVEMENT ==========")

    game_map = Map()

    game_map.move("East")

    assert game_map.player_row == 0
    assert game_map.player_col == 1

    game_map.move("South")

    assert game_map.player_row == 1
    assert game_map.player_col == 1

    game_map.move("West")

    assert game_map.player_row == 1
    assert game_map.player_col == 0

    game_map.move("North")

    assert game_map.player_row == 0
    assert game_map.player_col == 0

    game_map.display_map()

    print("TEST 17 PASSED")


    # TEST 18 - Map Boundaries
    print("\n========== TEST 18: BOUNDARIES ==========")

    game_map = Map()

    assert game_map.move("North") == False
    assert game_map.move("West") == False

    assert game_map.player_row == 0
    assert game_map.player_col == 0

    game_map.player_row = 4
    game_map.player_col = 4

    assert game_map.move("South") == False
    assert game_map.move("East") == False

    assert game_map.player_row == 4
    assert game_map.player_col == 4

    assert game_map.move("Invalid") == False

    print("TEST 18 PASSED")


    # TEST 19 - Interactive Movement
    print("\n========== TEST 19: INTERACTIVE MOVEMENT ==========")

    game_map = Map()

    game_map.display_map()

    for i in range(5):
        game_map.choose_direction()
        game_map.display_map()
    # TEST 20 - Random Monster
    print("\n========== TEST 20: RANDOM MONSTER ==========")

    enemy = generate_monster()
    enemy.display_stats()

    assert isinstance(enemy, monster)

    print("TEST 20 PASSED")


    # TEST 21 - Random Item
    print("\n========== TEST 21: RANDOM ITEM ==========")

    found_item = generate_item()
    found_item.display_stats()

    assert isinstance(found_item, item)

    print("TEST 21 PASSED")


    # TEST 22 - Random Weapon
    print("\n========== TEST 22: RANDOM WEAPON ==========")

    found_weapon = generate_weapon()
    found_weapon.display_stats()

    assert isinstance(found_weapon, weapon)

    print("TEST 22 PASSED")


    # TEST 23 - Starting Position
    print("\n========== TEST 23: STARTING POSITION ==========")

    P1 = player("Bob", 100, 20, 10, 1)
    game_map = Map()

    result = random_event(P1, game_map)

    assert result == "continue"
    assert P1.hp == 100
    assert P1.xp == 0

    print("TEST 23 PASSED")


    # TEST 24 - Interactive Random Event
    print("\n========== TEST 24: RANDOM EVENT ==========")

    P1 = player("Bob", 100, 20, 10, 1)
    game_map = Map()

    game_map.display_map()

    if game_map.choose_direction():

        game_map.display_map()

        result = random_event(P1, game_map)

        print("Event result:", result)

        P1.display_stats()


if __name__ == "__main__":
    run_tests()
