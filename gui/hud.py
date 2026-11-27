import pygame


class HUD:

    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 24)
        self.title_font = pygame.font.Font(None, 32)

    # Display text
    def draw_text(self, text, x, y, color=(255, 255, 255)):
        label = self.font.render(text, True, color)
        self.screen.blit(label, (x, y))

    # Draw a progress bar
    def draw_bar(self, x, y, width, height, value, maximum, color):

        ratio = value / maximum if maximum > 0 else 0
        ratio = max(0, min(1, ratio))

        # Background
        pygame.draw.rect(
            self.screen,
            (50, 50, 50),
            (x, y, width, height)
        )

        # Progress
        pygame.draw.rect(
            self.screen,
            color,
            (x, y, int(width * ratio), height)
        )

        # Border
        pygame.draw.rect(
            self.screen,
            (255, 255, 255),
            (x, y, width, height),
            1
        )

        # Value
        text = self.font.render(
            f"{value}/{maximum}", True, (255, 255, 255)
        )

        text_rect = text.get_rect(
            center=(x + width // 2, y + height // 2)
        )

        self.screen.blit(text, text_rect)

    # Display player statistics
    def draw(self, player):

        # Background panel
        pygame.draw.rect(
            self.screen,
            (25, 35, 25),
            (10, 50, 130, 500),
            border_radius=8
        )

        # Player name
        self.draw_text(player.name, 20, 70, (230, 200, 100))

        # Level
        self.draw_text(f"Level: {player.level}", 20, 110)

        # Health bar
        self.draw_text("Health", 20, 150)

        self.draw_bar(
            20, 175, 110, 22,
            player.hp,
            player.max_hp,
            (200, 40, 40)
        )

        # Experience bar
        self.draw_text("Experience", 20, 220)

        self.draw_bar(
            20, 245, 110, 22,
            player.xp,
            player.xp_required,
            (40, 100, 220)
        )

        # Attack
        self.draw_text(f"Attack: {player.attack}", 20, 300)

        # Defense
        self.draw_text(f"Defense: {player.defense}", 20, 335)

        # Equipped weapon
        self.draw_text("Weapon:", 20, 380)

        self.draw_text(
            player.equipped_weapon.name, 20, 405
        )

        # Weapon damage
        self.draw_text(
            f"Damage: +{player.equipped_weapon.damage}",
            20, 440
        )

        # Inventory
        self.draw_text(
            f"Items: {len(player.inventory)}", 20, 490
        )