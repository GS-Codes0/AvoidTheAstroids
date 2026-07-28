import pygame

class Button:
    def __init__(self, x, y, width, height, text, color, hover_color, border_thickness=2):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.border_thickness = border_thickness
        

    def draw(self, surface):
        # Draw the border
        border_rect = pygame.Rect(self.rect.x - self.border_thickness,
                                  self.rect.y - self.border_thickness,
                                  self.rect.width + (2 * self.border_thickness),
                                  self.rect.height + (2 * self.border_thickness))
        pygame.draw.rect(surface, self.color, border_rect)

        # Draw the main button
        if self.rect.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(surface, self.hover_color, self.rect)
        else:
            pygame.draw.rect(surface, self.color, self.rect)

        # Draw the text


# Example Usage:
if __name__ == "__main__":
    pygame.init()
    screen_width = 800
    screen_height = 600
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Pygame Button with Border")

    # Create a button instance
    my_button = Button(300, 250, 200, 50, "Click Me!", (0, 150, 0), (0, 200, 0),3)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False


        screen.fill((200, 200, 200))  # Fill screen with a light gray
        my_button.draw(screen)
        pygame.display.flip()

    pygame.quit()