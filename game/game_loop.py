from world.events import random_event
from game.save_system import save_game


# ==========================================
# GAME MENU
# ==========================================

def game_menu():

    print("\n================================")
    print("          GAME MENU")
    print("================================")

    print("1 - Move")
    print("2 - Display Map")
    print("3 - Display Player Stats")
    print("4 - Show Inventory")
    print("5 - Equip Weapon")
    print("6 - Save Game")
    print("7 - Return to Main Menu")

    return input("Your choice: ")


# ==========================================
# WEAPON MENU
# ==========================================

def weapon_menu(player):

    print("\n========== WEAPONS ==========")

    for i in range(len(player.weapons)):

        w = player.weapons[i]

        print(i + 1, "-", w.name, "| Damage:", w.damage)

    print("0 - Cancel")

    choice = input("Choose your weapon: ")

    if not choice.isdecimal():
        print("Invalid choice!")
        return

    if int(choice) == 0:
        return

    player.equip_weapon(int(choice) - 1)


# ==========================================
# GAME LOOP
# ==========================================

def game_loop(player, game_map):

    while player.is_alive():

        choice = game_menu()

        if choice == "1":

            old_row = game_map.player_row
            old_col = game_map.player_col

            game_map.choose_direction()

            if (old_row, old_col) != (
                game_map.player_row,
                game_map.player_col
            ):

                result = random_event(player, game_map)

                if result == "defeat":
                    print("Game Over!")
                    return

                elif result == "win":
                    print("Congratulations!")
                    print("You escaped the forest!")
                    return

                elif result == "escape":
                    game_map.player_row = old_row
                    game_map.player_col = old_col

                    print("You returned to your previous position.")

        elif choice == "2":
            game_map.display_map()

        elif choice == "3":
            player.display_stats()

        elif choice == "4":
            player.show_inventory()

        elif choice == "5":
            weapon_menu(player)

        elif choice == "6":
            save_game(player, game_map)

        elif choice == "7":
            print("Returning to main menu...")
            return

        else:
            print("Invalid choice! Try again.")