import pygame


class VictoryView:

    def __init__(self, screen, hero):

        self.screen = screen
        self.hero = hero

        self.title_font = pygame.font.Font(None, 85)
        self.font = pygame.font.Font(None, 32)

        self.menu_button = pygame.Rect(250, 470, 300, 55)

    def draw_text(self, text, y, color=(255, 255, 255)):

        label = self.font.render(text, True, color)

        self.screen.blit(
            label,
            label.get_rect(center=(400, y))
        )

    def handle_event(self, event):

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                if self.menu_button.collidepoint(event.pos):
                    return "menu"

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_RETURN:
                return "menu"

        return None

    def draw(self):

        self.screen.fill((20, 45, 25))

        title = self.title_font.render(
            "VICTORY!", True, (255, 215, 0)
        )

        self.screen.blit(
            title,
            title.get_rect(center=(400, 90))
        )

        self.draw_text("You defeated the Dragon!", 170)
        self.draw_text("The forest is finally safe.", 210)

        self.draw_text(
            f"Hero: {self.hero.name}", 280
        )

        self.draw_text(
            f"Final level: {self.hero.level}", 320
        )

        self.draw_text(
            f"HP: {self.hero.hp}/{self.hero.max_hp}", 360
        )

        self.draw_text(
            f"Weapon: {self.hero.equipped_weapon.name}", 400
        )

        color = (80, 100, 40)

        if self.menu_button.collidepoint(
            pygame.mouse.get_pos()
        ):
            color = (130, 140, 50)

        pygame.draw.rect(
            self.screen,
            color,
            self.menu_button,
            border_radius=8
        )

        self.draw_text("Main Menu", 497)