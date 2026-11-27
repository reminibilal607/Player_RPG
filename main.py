from game.menu import main_menu, new_game
from game.save_system import load_game
from game.game_loop import game_loop


def main():

    while True:

        choice = main_menu()

        if choice == "new_game":

            P1, game_map = new_game()

            game_loop(P1, game_map)

        elif choice == "load_game":

            P1, game_map = load_game()

            if P1 is not None:

                game_loop(P1, game_map)

        elif choice == "quit":

            print("Thank you for playing!")
            print("See you soon!")

            break


if __name__ == "__main__":
    main()