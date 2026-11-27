import pygame
from pathlib import Path

from world.game_map import Map
from gui.menu_view import MainMenu
from gui.hud import HUD
from gui.combat_view import CombatView
from gui.inventory_view import InventoryView
from gui.victory_view import VictoryView
from gui.defeat_view import DefeatView
from gui.audio_manager import AudioManager

from characters.player import player
from characters.boss import boss
from game.encounters import Encounter
from game.save_system import save_game, load_game

pygame.init()
audio = AudioManager()

WIDTH = 800
HEIGHT = 600
CELL_SIZE = 100

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Forest Adventure")

GREEN = (20, 50, 25)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

ASSETS = Path(__file__).resolve().parent / "assets" / "images"


# Load images
def load_image(name, size):

    image = pygame.image.load(
        str(ASSETS / name)
    ).convert_alpha()

    return pygame.transform.scale(image, size)


player_image = load_image("player.png", (80, 80))
forest_image = load_image("forest.png", (100, 100))
dragon_image = load_image("dragon.png", (80, 80))
start_image = load_image("start.png", (100, 100))


# Create a new adventure
def create_new_game():

    hero = player("Bob", 100, 20, 10, 1)

    game_map = Map()

    dragon = boss("Dragon", 300, 40, 25, 10, 500)

    return hero, game_map, dragon


# Create game objects
menu = MainMenu(screen)
hud = HUD(screen)
encounter = Encounter()

hero, game_map, dragon = create_new_game()

combat_view = None
inventory_view = None
victory_view = None
defeat_view = None

boss_combat = False
previous_position = (0, 0)

message = ""
message_time = 0

menu_message = ""

font = pygame.font.Font(None, 28)
small_font = pygame.font.Font(None, 24)

state = "menu"
audio.play_music("menu")

clock = pygame.time.Clock()
running = True
move_started = None
MOVE_DURATION = 200


# Main game loop
while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        # Main menu
        elif state == "menu":

            action = menu.handle_event(event)

            if action in ("new", "load", "quit"):
                audio.play_sound("click")

            # New game
            if action == "new":

                hero, game_map, dragon = create_new_game()

                combat_view = None
                inventory_view = None
                victory_view = None
                defeat_view = None

                boss_combat = False
                previous_position = (0, 0)

                message = ""
                menu_message = ""

                state = "playing"

            # Load saved game
            elif action == "load":

                try:

                    loaded_hero, loaded_map = load_game()

                    if loaded_hero is None or loaded_map is None:

                        menu_message = "No valid saved game found!"

                    elif not loaded_hero.is_alive():

                        menu_message = "This saved hero is defeated!"

                    elif not (
                        0 <= loaded_map.player_row < loaded_map.rows
                        and
                        0 <= loaded_map.player_col < loaded_map.cols
                    ):

                        menu_message = "Invalid saved position!"

                    else:

                        hero = loaded_hero
                        game_map = loaded_map

                        dragon = boss(
                            "Dragon", 300, 40, 25, 10, 500
                        )

                        combat_view = None
                        inventory_view = None
                        victory_view = None
                        defeat_view = None

                        boss_combat = False

                        # Avoid loading directly inside the boss fight
                        if game_map.grid[
                            game_map.player_row
                        ][game_map.player_col] == "B":

                            game_map.player_col -= 1

                        previous_position = (
                            game_map.player_row,
                            game_map.player_col
                        )

                        message = f"Welcome back, {hero.name}!"
                        message_time = pygame.time.get_ticks()

                        menu_message = ""

                        state = "playing"

                except (OSError, KeyError, IndexError,
                        TypeError, ValueError):

                    menu_message = "Unable to load saved game!"

            # Quit game
            elif action == "quit":

                running = False

        # Exploration
        elif state == "playing":

            if move_started is not None:
                continue

            if event.type == pygame.KEYDOWN:

                moved = False

                previous_position = (
                    game_map.player_row,
                    game_map.player_col
                )

                # Player movement
                if event.key == pygame.K_z:

                    moved = game_map.move("North")

                elif event.key == pygame.K_s:

                    moved = game_map.move("South")

                elif event.key == pygame.K_q:

                    moved = game_map.move("West")

                elif event.key == pygame.K_d:

                    moved = game_map.move("East")

                # Save game
                elif event.key == pygame.K_F5:

                    try:

                        save_game(hero, game_map)
                        audio.play_sound("save")

                        message = "Game saved successfully!"

                    except OSError:

                        message = "Unable to save game!"

                    message_time = pygame.time.get_ticks()

                # Main menu
                elif event.key == pygame.K_ESCAPE:

                    menu_message = ""

                    state = "menu"

                # Open inventory
                elif event.key == pygame.K_i:

                    inventory_view = InventoryView(
                        screen, hero
                    )

                    state = "inventory"

                # Equip next weapon
                elif event.key == pygame.K_e:

                    index = hero.weapons.index(
                        hero.equipped_weapon
                    )

                    next_index = (
                        index + 1
                    ) % len(hero.weapons)

                    hero.equip_weapon(next_index)

                    message = (
                        f"Equipped: "
                        f"{hero.equipped_weapon.name}"
                    )

                    message_time = pygame.time.get_ticks()

                if moved:
                    move_started = pygame.time.get_ticks()

        # Inventory
        elif state == "inventory":

            action = inventory_view.handle_event(event)

            if action == "back":

                state = "playing"

        # Combat
        elif state == "combat":

            result = combat_view.handle_event(event)

            # Victory
            if result == "victory":

                if boss_combat:

                    victory_view = VictoryView(
                        screen, hero
                    )

                    boss_combat = False

                    state = "victory"

                else:

                    message = combat_view.message

                    message_time = pygame.time.get_ticks()

                    state = "playing"

            # Escape
            elif result == "escape":

                if boss_combat:

                    dragon.hp = dragon.max_hp

                    game_map.player_row = previous_position[0]
                    game_map.player_col = previous_position[1]

                    boss_combat = False

                    message = "You escaped from the Dragon!"

                else:

                    message = "You escaped!"

                message_time = pygame.time.get_ticks()

                state = "playing"

            # Defeat
            elif result == "defeat":

                boss_combat = False

                defeat_view = DefeatView(
                    screen,
                    hero,
                    combat_view.enemy
                )

                state = "defeat"

        # Defeat screen
        elif state == "defeat":

            action = defeat_view.handle_event(event)

            # Restart adventure
            if action == "retry":

                hero, game_map, dragon = create_new_game()

                combat_view = None
                inventory_view = None
                victory_view = None
                defeat_view = None

                boss_combat = False

                previous_position = (0, 0)

                message = ""

                state = "playing"

            elif action == "menu":

                menu_message = ""

                state = "menu"

        # Victory screen
        elif state == "victory":

            action = victory_view.handle_event(event)

            if action == "menu":

                menu_message = ""

                state = "menu"

    # Resolve encounters only after the movement ends
    if state == "playing" and move_started is not None:
        if pygame.time.get_ticks() - move_started >= MOVE_DURATION:
            move_started = None
            cell = game_map.grid[
                game_map.player_row
            ][game_map.player_col]

            # Forest cell
            if cell == "F":

                event_type, reward = (
                    encounter.check_encounter()
                )

                # Monster encounter
                if event_type == "monster":

                    boss_combat = False

                    combat_view = CombatView(
                        screen, hero, reward
                    )

                    state = "combat"

                # Weapon reward
                elif event_type == "weapon":

                    hero.add_weapon(reward)

                    message = (
                        f"You found a {reward.name}!"
                    )

                # Item reward
                elif event_type == "item":

                    hero.add_item(reward)

                    message = (
                        f"You found a {reward.name}!"
                    )

                else:

                    message = "The forest is safe."

            # Starting camp
            elif cell == "S":

                message = "You are safe at the camp."

            # Final boss
            elif cell == "B":

                boss_combat = True

                combat_view = CombatView(
                    screen, hero, dragon
                )

                state = "combat"

            message_time = pygame.time.get_ticks()

    # Select background music according to the game state
    if state == "menu":
        audio.play_music("menu")
    elif state in ("playing", "inventory"):
        audio.play_music("forest")
    elif state == "combat":
        audio.play_music("boss" if boss_combat else "combat")
    elif state in ("victory", "defeat"):
        if audio.current_music is not None:
            audio.stop_music()

    # Display main menu
    if state == "menu":

        menu.draw()

        if menu_message:

            label = font.render(
                menu_message,
                True,
                (255, 100, 100)
            )

            screen.blit(
                label,
                label.get_rect(center=(400, 530))
            )

    # Display combat
    elif state == "combat":

        combat_view.draw()

    # Display inventory
    elif state == "inventory":

        inventory_view.draw()

    # Display victory screen
    elif state == "victory":

        victory_view.draw()

    # Display defeat screen
    elif state == "defeat":

        defeat_view.draw()

    # Display world map
    elif state == "playing":

        screen.fill(GREEN)

        for row in range(game_map.rows):

            for col in range(game_map.cols):

                x = col * CELL_SIZE + 150
                y = row * CELL_SIZE + 50

                screen.blit(forest_image, (x, y))

                # Starting camp
                if game_map.grid[row][col] == "S":

                    screen.blit(start_image, (x, y))

                # Dragon
                elif game_map.grid[row][col] == "B":

                    screen.blit(
                        dragon_image,
                        (x + 10, y + 10)
                    )

                # Cell borders
                pygame.draw.rect(
                    screen,
                    BLACK,
                    (x, y, CELL_SIZE, CELL_SIZE),
                    1
                )

        # Draw player
        player_x = game_map.player_col * CELL_SIZE + 150
        player_y = game_map.player_row * CELL_SIZE + 50

        if move_started is not None:
            progress = min(1.0, (pygame.time.get_ticks() - move_started) / MOVE_DURATION)
            start_row, start_col = previous_position
            player_x = 150 + CELL_SIZE * (start_col + (game_map.player_col - start_col) * progress)
            player_y = 50 + CELL_SIZE * (start_row + (game_map.player_row - start_row) * progress)

        screen.blit(
            player_image,
            (round(player_x + 10), round(player_y + 10))
        )

        # Draw HUD
        hud.draw(hero)

        # Display messages
        if message:

            if pygame.time.get_ticks() - message_time < 3000:

                label = font.render(
                    message, True, WHITE
                )

                screen.blit(
                    label,
                    label.get_rect(center=(400, 25))
                )

            else:

                message = ""

        # Display controls
        controls = small_font.render(
            "ZQSD: Move | E: Equip | I: Inventory | F5: Save | ESC: Menu",
            True,
            WHITE
        )

        screen.blit(
            controls,
            controls.get_rect(center=(400, 575))
        )

    pygame.display.flip()

    clock.tick(60)

audio.stop_all()
pygame.quit()