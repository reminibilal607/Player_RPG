import pygame


class DefeatView:

    def __init__(self, screen, hero, enemy):

        self.screen = screen
        self.hero = hero
        self.enemy = enemy

        self.title_font = pygame.font.Font(None, 85)
        self.font = pygame.font.Font(None, 32)

        self.retry_button = pygame.Rect(
            250, 440, 300, 50
        )

        self.menu_button = pygame.Rect(
            250, 510, 300, 50
        )

    def draw_text(self, text, y, color=(255, 255, 255)):

        label = self.font.render(text, True, color)

        self.screen.blit(
            label,
            label.get_rect(center=(400, y))
        )

    def draw_button(self, rect, text):

        color = (100, 40, 40)

        if rect.collidepoint(pygame.mouse.get_pos()):
            color = (160, 50, 50)

        pygame.draw.rect(
            self.screen,
            color,
            rect,
            border_radius=8
        )

        label = self.font.render(
            text, True, (255, 255, 255)
        )

        self.screen.blit(
            label,
            label.get_rect(center=rect.center)
        )

    def handle_event(self, event):

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                if self.retry_button.collidepoint(event.pos):
                    return "retry"

                if self.menu_button.collidepoint(event.pos):
                    return "menu"

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                return "menu"

            elif event.key == pygame.K_RETURN:
                return "retry"

        return None

    def draw(self):

        self.screen.fill((35, 15, 15))

        title = self.title_font.render(
            "GAME OVER", True, (220, 50, 50)
        )

        self.screen.blit(
            title,
            title.get_rect(center=(400, 80))
        )

        self.draw_text(
            "You have been defeated!", 160
        )

        self.draw_text(
            "Your adventure ends here...", 200
        )

        self.draw_text(
            f"Hero: {self.hero.name}", 270
        )

        self.draw_text(
            f"Final level: {self.hero.level}", 310
        )

        self.draw_text(
            f"HP: {self.hero.hp}/{self.hero.max_hp}",
            350,
            (220, 50, 50)
        )

        self.draw_text(
            f"Defeated by: {self.enemy.name}", 390
        )

        self.draw_button(
            self.retry_button, "Try Again"
        )

        self.draw_button(
            self.menu_button, "Main Menu"
        )