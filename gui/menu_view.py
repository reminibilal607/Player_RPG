import pygame


class MainMenu:

    def __init__(self, screen):
        self.screen = screen

        self.title_font = pygame.font.Font(None, 65)
        self.button_font = pygame.font.Font(None, 36)

        self.new_button = pygame.Rect(250, 230, 300, 60)
        self.load_button = pygame.Rect(250, 320, 300, 60)
        self.quit_button = pygame.Rect(250, 410, 300, 60)

    # Draw a button
    def draw_button(self, rect, text):

        mouse_pos = pygame.mouse.get_pos()

        if rect.collidepoint(mouse_pos):
            color = (150, 110, 50)
        else:
            color = (90, 60, 30)

        pygame.draw.rect(
            self.screen, color, rect, border_radius=10
        )

        pygame.draw.rect(
            self.screen, (220, 190, 100),
            rect, 2, border_radius=10
        )

        label = self.button_font.render(
            text, True, (255, 255, 255)
        )

        label_rect = label.get_rect(center=rect.center)

        self.screen.blit(label, label_rect)

    # Display the menu
    def draw(self):

        self.screen.fill((20, 50, 25))

        title = self.title_font.render(
            "Forest Adventure", True, (230, 200, 100)
        )

        title_rect = title.get_rect(center=(400, 120))

        self.screen.blit(title, title_rect)

        self.draw_button(self.new_button, "New Game")
        self.draw_button(self.load_button, "Load Game")
        self.draw_button(self.quit_button, "Quit Game")

    # Handle mouse clicks
    def handle_event(self, event):

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                if self.new_button.collidepoint(event.pos):
                    return "new"

                elif self.load_button.collidepoint(event.pos):
                    return "load"

                elif self.quit_button.collidepoint(event.pos):
                    return "quit"

        return None