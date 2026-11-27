import time

#Create the combat loop
def combat(player, monster):
    original_attack = player.attack
    original_defense = player.defense

    result = None

    print("The combat begins!")
    print(monster.name, "Level :", monster.level)

    while player.is_alive() and monster.is_alive():

        print("\nChoose your action:")
        print("1 - Attack")
        print("2 - Use an item")
        print("3 - Escape")

        choice = input("Your choice: ")

        if choice == "1":
            player.attack_target(monster)

        elif choice == "2":
            player.show_inventory()

            if len(player.inventory) == 0:
                continue

            index = input("Choose an item (0 to cancel): ")

            if not index.isdecimal():
                print("Invalid choice")
                continue

            if int(index) == 0:
                continue

            if not player.use_item(int(index) - 1):
                continue

        elif choice == "3":
            print("You escaped!")
            result = "escape"
            break

        else:
            print("Invalid choice")
            continue

        if monster.is_alive():
            monster.attack_target(player)

        time.sleep(1)

    # Restore original stats
    player.attack = original_attack
    player.defense = original_defense

    # Combat result
    if result == "escape":
        return "escape"

    elif player.is_alive():
        print("Victory!")
        player.gain_xp(monster.xp_reward)
        return "victory"

    else:
        print("Defeat!")
        return "defeat"
