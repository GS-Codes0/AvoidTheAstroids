import pygame
pygame.init()
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))

class Button:
    def __init__(self, x, y, width, height, text, default_color, hover_color, action=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.default_color = default_color
        self.hover_color = hover_color
        self.current_color = default_color  # Initialize with default color
        self.action = action
        # ... other initialization ...
    def draw(self, screen):
        mouse_pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mouse_pos):
            self.current_color = self.hover_color
        else:
            self.current_color = self.default_color

        pygame.draw.rect(screen, self.current_color, self.rect)
        # ... draw text on the button ...


# In your main game loop:
running = True
while running:
    # ... handle other events ...


    my_button = Button(300, 250, 200, 50, "Click Me!", (0, 150, 0), (0, 200, 0),3)

# Draw buttons
    my_button.draw(screen)
    