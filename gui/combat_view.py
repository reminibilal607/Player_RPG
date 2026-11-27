import pygame
import math
from pathlib import Path
from gui.audio_manager import AudioManager


class CombatView:

    def __init__(self, screen, hero, enemy):

        self.screen = screen
        self.hero = hero
        self.enemy = enemy
        self.audio = AudioManager()

        self.font = pygame.font.Font(None, 28)
        self.title_font = pygame.font.Font(None, 45)

        self.original_attack = hero.attack
        self.original_defense = hero.defense

        self.result = None
        self.message = f"A wild {enemy.name} appeared!"

        self.attack_button = pygame.Rect(70, 490, 200, 50)
        self.item_button = pygame.Rect(300, 490, 200, 50)
        self.escape_button = pygame.Rect(530, 490, 200, 50)

        self.show_items = False
        self.phase = None
        self.phase_start = 0
        self.hit = False
        self.floating = []
        self.display_hp = {id(hero): float(hero.hp), id(enemy): float(enemy.hp)}
        self.last_frame = pygame.time.get_ticks()
        self.level_flash = None

        # Images folder
        self.assets = (
            Path(__file__).resolve().parent.parent
            / "assets" / "images"
        )

        # Load player image
        self.hero_image = self.load_image(
            "player.png", (180, 180)
        )

        # Load enemy image automatically
        enemy_filename = (
            self.enemy.name.lower().replace(" ", "_")
            + ".png"
        )

        self.enemy_image = self.load_image(
            enemy_filename, (200, 200)
        )

    # Load image
    def load_image(self, filename, size):

        path = self.assets / filename

        try:

            image = pygame.image.load(
                str(path)
            ).convert_alpha()

            # Preserve original proportions
            width, height = image.get_size()

            ratio = min(
                size[0] / width,
                size[1] / height
            )

            new_size = (
                max(1, int(width * ratio)),
                max(1, int(height * ratio))
            )

            return pygame.transform.scale(
                image, new_size
            )

        except (FileNotFoundError, pygame.error):

            print(f"Image not found: {filename}")

            # Placeholder if image is missing
            image = pygame.Surface(
                size, pygame.SRCALPHA
            )

            pygame.draw.rect(
                image,
                (100, 100, 100),
                image.get_rect(),
                border_radius=10
            )

            label = self.font.render(
                "No image", True, (255, 255, 255)
            )

            image.blit(
                label,
                label.get_rect(
                    center=image.get_rect().center
                )
            )

            return image

    # Display text
    def draw_text(self, text, x, y):

        label = self.font.render(
            text, True, (255, 255, 255)
        )

        self.screen.blit(label, (x, y))

    # Display centered text
    def draw_centered_text(self, text, x, y):

        label = self.font.render(
            text, True, (255, 255, 255)
        )

        self.screen.blit(
            label,
            label.get_rect(center=(x, y))
        )

    # Display button
    def draw_button(self, rect, text):

        color = (90, 60, 30)

        if rect.collidepoint(pygame.mouse.get_pos()):
            color = (150, 110, 50)

        pygame.draw.rect(
            self.screen,
            color,
            rect,
            border_radius=8
        )

        pygame.draw.rect(
            self.screen,
            (220, 190, 100),
            rect,
            2,
            border_radius=8
        )

        label = self.font.render(
            text, True, (255, 255, 255)
        )

        self.screen.blit(
            label,
            label.get_rect(center=rect.center)
        )

    # Display health bar
    def draw_health(self, character, x, y, color):

        ratio = self.display_hp[id(character)] / character.max_hp

        ratio = max(0, min(1, ratio))

        pygame.draw.rect(
            self.screen,
            (60, 60, 60),
            (x, y, 250, 22),
            border_radius=5
        )

        if ratio > 0:

            pygame.draw.rect(
                self.screen,
                color,
                (x, y, int(250 * ratio), 22),
                border_radius=5
            )

        pygame.draw.rect(
            self.screen,
            (200, 200, 200),
            (x, y, 250, 22),
            2,
            border_radius=5
        )

        self.draw_centered_text(
            f"HP: {character.hp}/{character.max_hp}",
            x + 125,
            y + 38
        )

    # End combat
    def finish(self, result):

        self.hero.attack = self.original_attack
        self.hero.defense = self.original_defense

        self.result = result
        self.show_items = False

        if result == "victory":

            old_level = self.hero.level
            self.hero.gain_xp(self.enemy.xp_reward)
            self.audio.play_sound("victory")
            if self.hero.level > old_level:
                self.audio.play_sound("level_up")
                self.level_flash = pygame.time.get_ticks()

            self.message = (
                f"Victory! +{self.enemy.xp_reward} XP"
            )

        elif result == "defeat":

            self.audio.play_sound("defeat")
            self.message = "Defeat!"

        elif result == "escape":

            self.message = "You escaped!"

    def start_phase(self, phase):
        self.phase = phase
        self.phase_start = pygame.time.get_ticks()
        self.hit = False

    def attack(self):
        self.start_phase("hero")

    def use_item(self, index):
        if self.hero.use_item(index):
            self.audio.play_sound("potion")
            self.show_items = False
            self.message = "Item used!"
            self.start_phase("pause")

    def update(self):
        now = pygame.time.get_ticks()
        dt = min(100, now - self.last_frame)
        self.last_frame = now
        if self.phase:
            elapsed = now - self.phase_start
            if self.phase == "pause":
                if elapsed >= 350:
                    self.start_phase("enemy")
            else:
                if elapsed >= 180 and not self.hit:
                    self.hit = True
                    attacker, target = (self.hero, self.enemy) if self.phase == "hero" else (self.enemy, self.hero)
                    old_hp = target.hp
                    attacker.attack_target(target)
                    damage = old_hp - target.hp
                    self.audio.play_sound("attack" if self.phase == "hero" else "damage")
                    self.floating.append((target, damage, now))
                    if self.phase == "hero":
                        self.message = f"You dealt {damage} damage!"
                    else:
                        self.message += f" | Enemy damage: {damage}"
                if elapsed >= 650:
                    if self.phase == "hero":
                        if not self.enemy.is_alive():
                            self.phase = None
                            self.finish("victory")
                        else:
                            self.start_phase("enemy")
                    else:
                        self.phase = None
                        if not self.hero.is_alive():
                            self.finish("defeat")
        for character in (self.hero, self.enemy):
            key = id(character)
            self.display_hp[key] += (character.hp - self.display_hp[key]) * (1 - math.exp(-dt / 100))
            if abs(self.display_hp[key] - character.hp) < 0.1:
                self.display_hp[key] = float(character.hp)
        self.floating = [f for f in self.floating if now - f[2] < 750]

    def draw_character(self, image, character, x, y):
        now = pygame.time.get_ticks()
        phase = "hero" if character is self.hero else "enemy"
        if self.phase == phase:
            progress = min(1, (now - self.phase_start) / 360)
            x += int(65 * math.sin(math.pi * progress)) * (1 if phase == "hero" else -1)
        if any(target is character and now - start < 250 and (now - start) // 65 % 2 == 0 for target, damage, start in self.floating):
            image = image.copy()
            image.fill((110, 0, 0, 0), special_flags=pygame.BLEND_RGBA_ADD)
        self.screen.blit(image, image.get_rect(center=(x, y)))

    def draw_effects(self):
        now = pygame.time.get_ticks()
        for target, damage, start in self.floating:
            progress = (now - start) / 750
            label = self.title_font.render(f"-{damage}", True, (255, 100, 100))
            label.set_alpha(max(0, int(255 * (1 - progress))))
            x = 210 if target is self.hero else 590
            self.screen.blit(label, label.get_rect(center=(x, int(165 - 55 * progress))))
        if self.level_flash is not None and now - self.level_flash < 1800:
            label = self.title_font.render("LEVEL UP!", True, (255, 220, 80))
            self.screen.blit(label, label.get_rect(center=(210, 290)))

    # Handle events
    def handle_event(self, event):

        if self.phase is not None:
            return None

        if self.result is not None:

            if event.type == pygame.KEYDOWN:

                if event.key in (
                    pygame.K_RETURN,
                    pygame.K_KP_ENTER
                ):

                    return self.result

            return None

        if event.type == pygame.KEYDOWN:

            if self.show_items:

                if event.key == pygame.K_ESCAPE:

                    self.show_items = False

                elif event.unicode in "123456789" and event.unicode:

                    index = int(event.unicode) - 1

                    self.use_item(index)

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1 and not self.show_items:

                if self.attack_button.collidepoint(event.pos):

                    self.audio.play_sound("click")

                    self.attack()

                elif self.item_button.collidepoint(event.pos):

                    self.audio.play_sound("click")

                    if self.hero.inventory:

                        self.show_items = True

                    else:

                        self.message = "Inventory is empty!"

                elif self.escape_button.collidepoint(event.pos):

                    self.audio.play_sound("click")

                    self.finish("escape")

        return None

    # Display combat screen
    def draw(self):

        self.update()

        self.screen.fill((30, 40, 30))

        # Title
        title = self.title_font.render(
            "COMBAT", True, (230, 200, 100)
        )

        self.screen.blit(
            title,
            title.get_rect(center=(400, 35))
        )

        # Player panel
        pygame.draw.rect(
            self.screen,
            (40, 55, 40),
            (40, 70, 340, 350),
            border_radius=12
        )

        # Enemy panel
        pygame.draw.rect(
            self.screen,
            (55, 35, 35),
            (420, 70, 340, 350),
            border_radius=12
        )

        # Player name
        self.draw_centered_text(
            f"{self.hero.name} - Level {self.hero.level}",
            210, 95
        )

        # Enemy name
        self.draw_centered_text(
            f"{self.enemy.name} - Level {self.enemy.level}",
            590, 95
        )

        self.draw_character(self.hero_image, self.hero, 210, 215)
        self.draw_character(self.enemy_image, self.enemy, 590, 215)
        self.draw_effects()

        # Player health
        self.draw_health(
            self.hero,
            85,
            325,
            (40, 190, 70)
        )

        # Enemy health
        self.draw_health(
            self.enemy,
            465,
            325,
            (210, 45, 45)
        )

        # Player statistics
        self.draw_centered_text(
            f"ATK: {self.hero.attack} | DEF: {self.hero.defense}",
            210, 395
        )

        # Enemy statistics
        self.draw_centered_text(
            f"ATK: {self.enemy.attack} | DEF: {self.enemy.defense}",
            590, 395
        )

        # VS text
        vs = self.title_font.render(
            "VS", True, (230, 200, 100)
        )

        self.screen.blit(
            vs,
            vs.get_rect(center=(400, 215))
        )

        # Combat message
        self.draw_centered_text(
            self.message,
            400, 450
        )

        # Combat finished
        if self.result is not None:

            self.draw_centered_text(
                "Press ENTER to continue",
                400, 520
            )

        # Inventory selection
        elif self.show_items:

            pygame.draw.rect(
                self.screen,
                (25, 25, 25),
                (180, 90, 440, 420),
                border_radius=12
            )

            pygame.draw.rect(
                self.screen,
                (220, 190, 100),
                (180, 90, 440, 420),
                2,
                border_radius=12
            )

            self.draw_text(
                "Choose an item:",
                210, 110
            )

            for i, item in enumerate(
                self.hero.inventory[:9]
            ):

                self.draw_text(
                    f"{i + 1} - {item.name}",
                    210,
                    150 + i * 30
                )

            self.draw_text(
                "Press ESC to cancel",
                210, 460
            )

        # Combat buttons
        elif self.phase is not None:
            self.draw_centered_text("Combat in progress...", 400, 520)
        else:

            self.draw_button(
                self.attack_button,
                "Attack"
            )

            self.draw_button(
                self.item_button,
                "Use Item"
            )

            self.draw_button(
                self.escape_button,
                "Escape"
            )

        # Bottom information
        self.draw_centered_text(
            f"Equipped weapon: {self.hero.equipped_weapon.name}",
            400, 575
        )