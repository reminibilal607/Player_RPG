import pygame

from equipment.items import potion


class InventoryView:

    def __init__(self, screen, hero):

        self.screen = screen
        self.hero = hero

        self.font = pygame.font.Font(None, 26)
        self.title_font = pygame.font.Font(None, 45)

        self.message = ""

        self.weapon_buttons = []
        self.item_buttons = []

        self.weapon_page = 0
        self.item_page = 0
        self.page_size = 5

        self.back_button = pygame.Rect(300, 540, 200, 40)

    # Display text
    def draw_text(self, text, x, y, color=(255, 255, 255)):

        label = self.font.render(text, True, color)
        self.screen.blit(label, (x, y))

    # Display button
    def draw_button(self, rect, text, selected=False):

        color = (45, 70, 45)

        if rect.collidepoint(pygame.mouse.get_pos()):
            color = (70, 100, 60)

        if selected:
            color = (100, 100, 40)

        pygame.draw.rect(
            self.screen, color, rect, border_radius=6
        )

        pygame.draw.rect(
            self.screen, (180, 160, 90),
            rect, 2, border_radius=6
        )

        label = self.font.render(
            text, True, (255, 255, 255)
        )

        self.screen.blit(
            label, label.get_rect(center=rect.center)
        )

    # Handle player actions
    def handle_event(self, event):

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                return "back"

            # Weapon pages
            elif event.key == pygame.K_RIGHT:

                if (self.weapon_page + 1) * self.page_size < len(self.hero.weapons):
                    self.weapon_page += 1

            elif event.key == pygame.K_LEFT:

                self.weapon_page = max(
                    0, self.weapon_page - 1
                )

            # Item pages
            elif event.key == pygame.K_DOWN:

                if (self.item_page + 1) * self.page_size < len(self.hero.inventory):
                    self.item_page += 1

            elif event.key == pygame.K_UP:

                self.item_page = max(
                    0, self.item_page - 1
                )

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                if self.back_button.collidepoint(event.pos):
                    return "back"

                # Equip a weapon
                for rect, index in self.weapon_buttons:

                    if rect.collidepoint(event.pos):

                        self.hero.equip_weapon(index)

                        self.message = (
                            f"Equipped: "
                            f"{self.hero.equipped_weapon.name}"
                        )

                        return None

                # Use an item
                for rect, index in self.item_buttons:

                    if rect.collidepoint(event.pos):

                        if index >= len(self.hero.inventory):
                            return None

                        item = self.hero.inventory[index]

                        if isinstance(item, potion):

                            if self.hero.hp == self.hero.max_hp:

                                self.message = "Your HP is already full!"

                            else:

                                old_hp = self.hero.hp

                                self.hero.use_item(index)

                                restored = self.hero.hp - old_hp

                                self.message = (
                                    f"HP restored: {restored}"
                                )

                                self.item_buttons = []

                                self.item_page = min(
                                    self.item_page,
                                    max(
                                        0,
                                        (len(self.hero.inventory) - 1)
                                        // self.page_size
                                    )
                                )

                        else:

                            self.message = (
                                "This item can only be used in combat!"
                            )

                        return None

        return None

    # Display inventory
    def draw(self):

        self.screen.fill((25, 40, 30))

        self.weapon_buttons = []
        self.item_buttons = []

        # Title
        title = self.title_font.render(
            "INVENTORY", True, (230, 200, 100)
        )

        self.screen.blit(
            title, title.get_rect(center=(400, 35))
        )

        # Player information
        self.draw_text(
            f"Player: {self.hero.name}", 30, 80
        )

        self.draw_text(
            f"HP: {self.hero.hp}/{self.hero.max_hp}",
            300, 80
        )

        self.draw_text(
            f"Level: {self.hero.level}", 650, 80
        )

        # Sections
        self.draw_text(
            "WEAPONS", 30, 125, (230, 200, 100)
        )

        self.draw_text(
            "ITEMS", 420, 125, (230, 200, 100)
        )

        pygame.draw.line(
            self.screen, (150, 150, 150),
            (400, 120), (400, 450), 2
        )

        # Display weapons
        start = self.weapon_page * self.page_size
        end = start + self.page_size

        for i, w in enumerate(self.hero.weapons[start:end]):

            index = start + i

            rect = pygame.Rect(
                30, 160 + i * 55, 350, 45
            )

            equipped = w == self.hero.equipped_weapon

            text = f"{w.name} | +{w.damage} DMG"

            if equipped:
                text += " [E]"

            self.draw_button(rect, text, equipped)

            self.weapon_buttons.append((rect, index))

        # Display items
        start = self.item_page * self.page_size
        end = start + self.page_size

        if not self.hero.inventory:

            self.draw_text("Inventory is empty", 420, 170)

        for i, item in enumerate(self.hero.inventory[start:end]):

            index = start + i

            rect = pygame.Rect(
                420, 160 + i * 55, 350, 45
            )

            text = f"{item.name} | +{item.value}"

            self.draw_button(rect, text)

            self.item_buttons.append((rect, index))

        # Pagination
        self.draw_text(
            f"Page {self.weapon_page + 1} | LEFT / RIGHT",
            30, 445
        )

        self.draw_text(
            f"Page {self.item_page + 1} | UP / DOWN",
            420, 445
        )

        # Equipped weapon
        self.draw_text(
            f"Equipped: {self.hero.equipped_weapon.name}",
            30, 480, (230, 200, 100)
        )

        # Display message
        self.draw_text(
            self.message, 30, 510
        )

        # Back button
        self.draw_button(self.back_button, "Back to Forest")