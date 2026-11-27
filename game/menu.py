from characters.player import player
from world.game_map import Map


# Main menu
def main_menu():

    while True:

        print("\n================================")
        print("       FOREST ADVENTURE")
        print("================================")

        print("1 - New Game")
        print("2 - Load Game")
        print("3 - Quit Game")

        choice = input("Your choice: ")

        if choice == "1":
            return "new_game"

        elif choice == "2":
            return "load_game"

        elif choice == "3":
            return "quit"

        else:
            print("Invalid choice! Try again.")


# Create a new game
def new_game():

    name = input("Enter your character name: ").strip()

    if name == "":
        name = "Bob"

    P1 = player(name, 100, 20, 10, 1)

    game_map = Map()

    print("\nWelcome,", P1.name)
    print("You wake up in a mysterious forest.")
    print("You only have a knife.")
    print("Explore the forest and defeat the final boss!")

    return P1, game_map