import pygame
import time
import random
pygame.font.init()

WIDTH, HEIGHT = 800, 600
WIN = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.init()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)
YELLOW = (255,255,0)
ORANGE = (255, 165, 0)
PURPLE = (160, 32, 240)

button_width = 100
button_height = 50
button_spacing = 20

rect_x = 300
rect_y = 200
rect_width = 200
rect_height = 150

font = pygame.font.SysFont("timesnewroman", 30)
Font2 = pygame.font.SysFont("timesnewroman", 80) 
Font4 = pygame.font.SysFont("timesnewroman", 50) 
Font3 = pygame.font.Font(None, 30)

text_colour = (255,255,255)
player_colour = "white"
rect_colour = WHITE

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Avoid the asteroids!")

red_button_rect = pygame.Rect(50, 50, button_width, button_height)
orange_button_rect = pygame.Rect(50, 50 + button_height + button_spacing, button_width, button_height)
yellow_button_rect = pygame.Rect(50, 50 + 2 * (button_height + button_spacing), button_width, button_height)
green_button_rect = pygame.Rect(50, 260, button_width, button_height)
blue_button_rect = pygame.Rect(50, 330, button_width, button_height)
purple_button_rect = pygame.Rect(50, 400, button_width, button_height)
back_button_rect = pygame.Rect(50,500,button_width, button_height )

button_visible = True
text_content = "Back"
text_content2 = "Colours:"
text_content3 = "Difficulties:"
text_content4 = "Back to Difficulties"


text_surface = font.render(text_content, True, WHITE)
text_surface2 = Font2.render(text_content2, True, WHITE)
text_surface3 = Font2.render(text_content3, True, WHITE)
text_surface4 = font.render(text_content4, True, WHITE)
rectangle = pygame.Rect(rect_x, rect_y, rect_width, rect_height)
text_surface_rect = text_surface.get_rect(center=back_button_rect.center)

class Button:
    def __init__(self, x, y, width, height, text, color,  action=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.current_color2 = player_colour
        self.current_color = color
        self.action = action
        self.font = pygame.font.Font(None, 40) # Default font, size 36
    def draw(self, surface):

        pygame.draw.rect(surface, self.current_color, self.rect)
        
        # Render text
        text_surface = self.font.render(self.text, True, WHITE)

        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                if self.action:
                    self.action()




    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)
def change_rect_color(new_color):
    global rect_colour  # Declare as global to modify the global variable
    rect_colour = new_color

player_colour = "white"

def color_button_clicked():
    BG2 = pygame.transform.scale(pygame.image.load("BG2.jpg"), (WIDTH,HEIGHT))
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if red_button_rect.collidepoint(mouse_pos):
                    change_rect_color(RED)
                elif green_button_rect.collidepoint(mouse_pos):
                    change_rect_color(GREEN)
                elif blue_button_rect.collidepoint(mouse_pos):
                    change_rect_color(BLUE)
                elif orange_button_rect.collidepoint(mouse_pos):
                    change_rect_color(ORANGE)
                elif yellow_button_rect.collidepoint(mouse_pos):
                    change_rect_color(YELLOW)   
                elif purple_button_rect.collidepoint(mouse_pos):
                    change_rect_color(PURPLE)
                elif back_button_rect.collidepoint(mouse_pos):               
                    play_screen1()





        # Drawing
        screen.blit(BG2, (0, 0))  # blit backround

        # Draw the rectangle with the current color
        pygame.draw.rect(screen, rect_colour, rectangle)


        pygame.draw.rect(screen, WHITE, back_button_rect, 2)
        screen.blit(text_surface, text_surface_rect)
        #screen.blit(text_surface2, (275,75))
        screen.blit(text_surface2, (WIDTH/2 - text_surface2.get_width()/2, HEIGHT/5 - text_surface2.get_height()/2))
        # Draw the color change buttons
        pygame.draw.rect(screen, RED, red_button_rect)
        pygame.draw.rect(screen, ORANGE, orange_button_rect)
        pygame.draw.rect(screen, YELLOW, yellow_button_rect)
        pygame.draw.rect(screen, GREEN, green_button_rect)
        pygame.draw.rect(screen, BLUE, blue_button_rect)
        pygame.draw.rect(screen, PURPLE, purple_button_rect)

        # Update the display
        pygame.display.flip()

    # Quit Pygame
    pygame.quit()

def color2_button_clicked():
    BG2 = pygame.transform.scale(pygame.image.load("BG2.jpg"), (WIDTH,HEIGHT))
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if red_button_rect.collidepoint(mouse_pos):
                    change_rect_color(RED)
                elif green_button_rect.collidepoint(mouse_pos):
                    change_rect_color(GREEN)
                elif blue_button_rect.collidepoint(mouse_pos):
                    change_rect_color(BLUE)
                elif orange_button_rect.collidepoint(mouse_pos):
                    change_rect_color(ORANGE)
                elif yellow_button_rect.collidepoint(mouse_pos):
                    change_rect_color(YELLOW)   
                elif purple_button_rect.collidepoint(mouse_pos):
                    change_rect_color(PURPLE)
                elif back_button_rect.collidepoint(mouse_pos):               
                    play_screen2()





        # Drawing
        screen.blit(BG2, (0, 0))  # blit backround

        # Draw the rectangle with the current color
        pygame.draw.rect(screen, rect_colour, rectangle)


        pygame.draw.rect(screen, WHITE, back_button_rect, 2)
        screen.blit(text_surface, text_surface_rect)
        #screen.blit(text_surface2, (275,75))
        screen.blit(text_surface2, (WIDTH/2 - text_surface2.get_width()/2, HEIGHT/5 - text_surface2.get_height()/2))
        # Draw the color change buttons
        pygame.draw.rect(screen, RED, red_button_rect)
        pygame.draw.rect(screen, ORANGE, orange_button_rect)
        pygame.draw.rect(screen, YELLOW, yellow_button_rect)
        pygame.draw.rect(screen, GREEN, green_button_rect)
        pygame.draw.rect(screen, BLUE, blue_button_rect)
        pygame.draw.rect(screen, PURPLE, purple_button_rect)

        # Update the display
        pygame.display.flip()

    # Quit Pygame
    pygame.quit()

def color3_button_clicked():
    BG2 = pygame.transform.scale(pygame.image.load("BG2.jpg"), (WIDTH,HEIGHT))
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if red_button_rect.collidepoint(mouse_pos):
                    change_rect_color(RED)
                elif green_button_rect.collidepoint(mouse_pos):
                    change_rect_color(GREEN)
                elif blue_button_rect.collidepoint(mouse_pos):
                    change_rect_color(BLUE)
                elif orange_button_rect.collidepoint(mouse_pos):
                    change_rect_color(ORANGE)
                elif yellow_button_rect.collidepoint(mouse_pos):
                    change_rect_color(YELLOW)   
                elif purple_button_rect.collidepoint(mouse_pos):
                    change_rect_color(PURPLE)
                elif back_button_rect.collidepoint(mouse_pos):               
                    play_screen3()





        # Drawing
        screen.blit(BG2, (0, 0))  # blit backround

        # Draw the rectangle with the current color
        pygame.draw.rect(screen, rect_colour, rectangle)


        pygame.draw.rect(screen, WHITE, back_button_rect, 2)
        screen.blit(text_surface, text_surface_rect)
        #screen.blit(text_surface2, (275,75))
        screen.blit(text_surface2, (WIDTH/2 - text_surface2.get_width()/2, HEIGHT/5 - text_surface2.get_height()/2))
        # Draw the color change buttons
        pygame.draw.rect(screen, RED, red_button_rect)
        pygame.draw.rect(screen, ORANGE, orange_button_rect)
        pygame.draw.rect(screen, YELLOW, yellow_button_rect)
        pygame.draw.rect(screen, GREEN, green_button_rect)
        pygame.draw.rect(screen, BLUE, blue_button_rect)
        pygame.draw.rect(screen, PURPLE, purple_button_rect)

        # Update the display
        pygame.display.flip()

    # Quit Pygame
    pygame.quit()
    










def start_button_clicked():
    def button_clicked():
        play_screen1()
    def button_clicked2():#normal mode code
        play_screen2()
    def button_clicked3():#hard mode code
        play_screen3()


    my_button = Button(50, 275, 200, 200, "Easy!", "blue", button_clicked)
    my_button2 = Button(300, 275, 200, 200, "Normal!", "Green", button_clicked2)
    my_button3 = Button(550, 275, 200, 200, "Hard!", "red", button_clicked3)
    BG2 = pygame.transform.scale(pygame.image.load("BG2.jpg"), (WIDTH,HEIGHT))
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos 
                if back_button_rect.collidepoint(mouse_pos):
                    home_screen()
            my_button.handle_event(event)
            my_button2.handle_event(event) 
            my_button3.handle_event(event)
        screen.blit(BG2, (0, 0))
        
        pygame.draw.rect(screen, WHITE, back_button_rect, 2)
        
        screen.blit(text_surface, text_surface_rect)
        screen.blit(text_surface3, (WIDTH/2 - text_surface3.get_width()/2, HEIGHT/3 - text_surface3.get_height()/2))  # Handle button clicks
              # Handle button clicks

        my_button.draw(screen)
        my_button2.draw(screen)
        my_button3.draw(screen) # Draw the button

        pygame.display.flip() # Update the display

    pygame.quit()

def start_button2_clicked():
    BG2 = pygame.transform.scale(pygame.image.load("BG2.jpg"), (WIDTH,HEIGHT))
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if red_button_rect.collidepoint(mouse_pos):
                    change_rect_color(RED)
                elif green_button_rect.collidepoint(mouse_pos):
                    change_rect_color(GREEN)
                elif blue_button_rect.collidepoint(mouse_pos):
                    change_rect_color(BLUE)
                elif orange_button_rect.collidepoint(mouse_pos):
                    change_rect_color(ORANGE)
                elif yellow_button_rect.collidepoint(mouse_pos):
                    change_rect_color(YELLOW)   
                elif purple_button_rect.collidepoint(mouse_pos):
                    change_rect_color(PURPLE)
                elif back_button_rect.collidepoint(mouse_pos):               
                    home_screen()





        # Drawing
        screen.blit(BG2, (0, 0))  # blit backround

        # Draw the rectangle with the current color
        pygame.draw.rect(screen, rect_colour, rectangle)


        pygame.draw.rect(screen, WHITE, back_button_rect, 2)
        screen.blit(text_surface, text_surface_rect)
        #screen.blit(text_surface2, (275,75))
        screen.blit(text_surface2, (WIDTH/2 - text_surface2.get_width()/2, HEIGHT/5 - text_surface2.get_height()/2))
        # Draw the color change buttons
        pygame.draw.rect(screen, RED, red_button_rect)
        pygame.draw.rect(screen, ORANGE, orange_button_rect)
        pygame.draw.rect(screen, YELLOW, yellow_button_rect)
        pygame.draw.rect(screen, GREEN, green_button_rect)
        pygame.draw.rect(screen, BLUE, blue_button_rect)
        pygame.draw.rect(screen, PURPLE, purple_button_rect)

        # Update the display
        pygame.display.flip()

    # Quit Pygame
    pygame.quit()


def home_screen():
    
    start_button = Button(50, 275, 350, 200, "Select your Difficulty!", "blue", start_button_clicked)
    start_button2 = Button(400, 276.5, 350, 200, "Select a colour!", "red",  start_button2_clicked)
    BG2 = pygame.transform.scale(pygame.image.load("BG2.jpg"), (WIDTH,HEIGHT))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            screen.blit(BG2, (0, 0))
             # Clear screen with black
            
            start_text = Font2.render("Avoid the Asteroids!", 1, "white")

            WIN.blit(start_text, (WIDTH/2 - start_text.get_width()/2, HEIGHT/3 - start_text.get_height()/2))
            start_button.handle_event(event)
            start_button2.handle_event(event)
            # Handle button clicks

        start_button.draw(screen)
        start_button2.draw(screen)

        pygame.display.flip() # Update the display






    pygame.quit()


def easy_button_clicked():
        
        WIDTH, HEIGHT = 1000, 800
        WIN = pygame.display.set_mode((WIDTH,HEIGHT))
        pygame.display.set_caption("Avoid the Asteroids!")
        BG = pygame.transform.scale(pygame.image.load("bg.jpeg"), (WIDTH,HEIGHT))

        PLAYER_WIDTH=40
        PLAYER_HEIGHT=40
        PLAYER_VEL = 5
        
        ASTEROID_WIDTH = 50
        ASTEROID_HEIGHT = 60
        ASTEROID_VEL = 3

        Font = pygame.font.SysFont("timesnewroman", 40)

        def draw(player, elapsed_time, asteroids ):
            WIN.blit(BG, (0, 0))
            time_text = Font.render(f"Score: {round(elapsed_time)}", 1, "white")
            WIN.blit(time_text, (10,10))
            new_var = player_colour
            pygame.draw.rect(WIN, rect_colour, player)

            for asteroid in asteroids:
                pygame.draw.rect(WIN,"Gray", asteroid)



            pygame.display.update()




        def main():
            run = True

            player = pygame.Rect(200, HEIGHT - PLAYER_HEIGHT, 
                                PLAYER_WIDTH, PLAYER_HEIGHT)
            clock = pygame.time.Clock()

            start_time = time.time()
            elaspsed_time = 0

            asteroid_add_increment = 2000
            asteroid_count = 0

            asteroids = []
            hit = False

            while run:
                asteroid_count += clock.tick(75)
                elapsed_time = time.time() - start_time

                if asteroid_count > asteroid_add_increment:
                    for _ in range(3):
                        asteroid_x = random.randint(0, WIDTH - ASTEROID_WIDTH)
                        asteroid = pygame.Rect(asteroid_x, -ASTEROID_HEIGHT, ASTEROID_WIDTH, ASTEROID_HEIGHT)
                        asteroids.append(asteroid)
                    asteroid_add_increment = max(200, asteroid_add_increment - 75)
                    asteroid_count = 0


                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        run = False
                        break

                keys = pygame.key.get_pressed()
                if keys[pygame.K_a] and player.x - PLAYER_VEL >=0 or keys[pygame.K_LEFT] and player.x - PLAYER_VEL >=0:
                    player.x -= PLAYER_VEL
                if keys[pygame.K_d] and player.x + PLAYER_VEL + player.width <=WIDTH or keys[pygame.K_RIGHT] and player.x + PLAYER_VEL + player.width <=WIDTH:
                    player.x += PLAYER_VEL

                for asteroid in asteroids[:]:
                    asteroid.y += ASTEROID_VEL
                    if asteroid.y > HEIGHT:
                        asteroids.remove(asteroid)
                    elif asteroid.y  + asteroid.height >= player.y and asteroid.colliderect(player):
                        asteroids.remove(asteroid)
                        hit = True
                        break

                if hit:
                    #running = True
                    #while running:
                        #for event in pygame.event.get():
                            #if event.type == pygame.QUIT:
                                #running = False
                            #if event.type == pygame.MOUSEBUTTONDOWN:
                                #mouse_pos = event.pos 
                                #if back_button_rect.collidepoint(mouse_pos):
                                    #button_clicked()
                    #BG = pygame.transform.scale(pygame.image.load("bg.jpeg"), (0,0))
                    #WIN.blit(BG, (0, 0))
                    #screen.fill(0,0,0)
                    #pygame.draw.rect(screen, WHITE, back_button_rect, 2)
                    #screen.blit(text_surface, text_surface_rect)
                    lost_text = Font.render("You Lost!", 1, "white")
                    time_text = Font.render(f"Score: {round(elapsed_time)}", 1, "white")
                    
                    WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2))
                    WIN.blit(time_text, (WIDTH/2 - time_text.get_width()/2, HEIGHT/2 - time_text.get_height()/2 +40))

                    pygame.display.update()
                    pygame.time.delay(500)
                    break

                draw(player, elapsed_time, asteroids)

            pygame.quit()

        if __name__ == "__main__":
            main()

        if detector == False:
            detector = True

def normal_button_clicked():
        
        WIDTH, HEIGHT = 1000, 800
        WIN = pygame.display.set_mode((WIDTH,HEIGHT))
        pygame.display.set_caption("Avoid the Asteroids!")
        BG = pygame.transform.scale(pygame.image.load("bg.jpeg"), (WIDTH,HEIGHT))

        PLAYER_WIDTH=40
        PLAYER_HEIGHT=40
        PLAYER_VEL = 5

        ASTEROID_WIDTH = 50
        ASTEROID_HEIGHT = 60
        ASTEROID_VEL = 3

        Font = pygame.font.SysFont("timesnewroman", 40)

        def draw(player, elapsed_time, asteroids ):
            WIN.blit(BG, (0, 0))
            time_text = Font.render(f"Score: {round(elapsed_time)}", 1, "white")
            WIN.blit(time_text, (10,10))
            pygame.draw.rect(WIN, rect_colour, player)

            for asteroid in asteroids:
                pygame.draw.rect(WIN,"Gray", asteroid)



            pygame.display.update()


        def main():
            run = True

            player = pygame.Rect(200, HEIGHT - PLAYER_HEIGHT, 
                                PLAYER_WIDTH, PLAYER_HEIGHT)
            clock = pygame.time.Clock()

            start_time = time.time()
            elaspsed_time = 0

            asteroid_add_increment = 1500
            asteroid_count = 0

            asteroids = []
            hit = False

            while run:
                asteroid_count += clock.tick(75)
                elapsed_time = time.time() - start_time

                if asteroid_count > asteroid_add_increment:
                    for _ in range(3):
                        asteroid_x = random.randint(0, WIDTH - ASTEROID_WIDTH)
                        asteroid = pygame.Rect(asteroid_x, -ASTEROID_HEIGHT, ASTEROID_WIDTH, ASTEROID_HEIGHT)
                        asteroids.append(asteroid)
                    asteroid_add_increment = max(200, asteroid_add_increment - 50)
                    asteroid_count = 0


                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        run = False
                        break

                keys = pygame.key.get_pressed()
                if keys[pygame.K_a] and player.x - PLAYER_VEL >=0 or keys[pygame.K_LEFT] and player.x - PLAYER_VEL >=0:
                    player.x -= PLAYER_VEL
                if keys[pygame.K_d] and player.x + PLAYER_VEL + player.width <=WIDTH or keys[pygame.K_RIGHT] and player.x + PLAYER_VEL + player.width <=WIDTH:
                    player.x += PLAYER_VEL

                for asteroid in asteroids[:]:
                    asteroid.y += ASTEROID_VEL
                    if asteroid.y > HEIGHT:
                        asteroids.remove(asteroid)
                    elif asteroid.y  + asteroid.height >= player.y and asteroid.colliderect(player):
                        asteroids.remove(asteroid)
                        hit = True
                        break

                if hit:
                    lost_text = Font.render("You Lost!", 1, "white")
                    time_text = Font.render(f"Score: {round(elapsed_time)}", 1, "white")
                    WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2))
                    WIN.blit(time_text, (WIDTH/2 - time_text.get_width()/2, HEIGHT/2 - time_text.get_height()/2 +40))
                    pygame.display.update()
                    pygame.time.delay(500)
                    break

                draw(player, elapsed_time, asteroids)

            pygame.quit()

        if __name__ == "__main__":
            main()

def hard_button_clicked():
        WIDTH, HEIGHT = 1000, 800
        WIN = pygame.display.set_mode((WIDTH,HEIGHT))
        pygame.display.set_caption("Avoid the Asteroids!")
        BG = pygame.transform.scale(pygame.image.load("bg.jpeg"), (WIDTH,HEIGHT))

        PLAYER_WIDTH=40
        PLAYER_HEIGHT=40
        PLAYER_VEL = 5

        ASTEROID_WIDTH = 50
        ASTEROID_HEIGHT = 60
        ASTEROID_VEL = 3

        Font = pygame.font.SysFont("timesnewroman", 40)

        def draw(player, elapsed_time, asteroids ):
            WIN.blit(BG, (0, 0))
            time_text = Font.render(f"Score: {round(elapsed_time)}", 1, "white")
            WIN.blit(time_text, (10,10))
            pygame.draw.rect(WIN, rect_colour, player)

            for asteroid in asteroids:
                pygame.draw.rect(WIN,"Gray", asteroid)



            pygame.display.update()


        def main():
            run = True

            player = pygame.Rect(200, HEIGHT - PLAYER_HEIGHT, 
                                PLAYER_WIDTH, PLAYER_HEIGHT)
            clock = pygame.time.Clock()

            start_time = time.time()
            elaspsed_time = 0

            asteroid_add_increment = 1000
            asteroid_count = 0

            asteroids = []
            hit = False

            while run:
                asteroid_count += clock.tick(75)
                elapsed_time = time.time() - start_time

                if asteroid_count > asteroid_add_increment:
                    for _ in range(3):
                        asteroid_x = random.randint(0, WIDTH - ASTEROID_WIDTH)
                        asteroid = pygame.Rect(asteroid_x, -ASTEROID_HEIGHT, ASTEROID_WIDTH, ASTEROID_HEIGHT)
                        asteroids.append(asteroid)
                    asteroid_add_increment = max(200, asteroid_add_increment - 30)
                    asteroid_count = 0


                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        run = False
                        break

                keys = pygame.key.get_pressed()
                if keys[pygame.K_a] and player.x - PLAYER_VEL >=0 or keys[pygame.K_LEFT] and player.x - PLAYER_VEL >=0:
                    player.x -= PLAYER_VEL
                if keys[pygame.K_d] and player.x + PLAYER_VEL + player.width <=WIDTH or keys[pygame.K_RIGHT] and player.x + PLAYER_VEL + player.width <=WIDTH:
                    player.x += PLAYER_VEL

                for asteroid in asteroids[:]:
                    asteroid.y += ASTEROID_VEL
                    if asteroid.y > HEIGHT:
                        asteroids.remove(asteroid)
                    elif asteroid.y  + asteroid.height >= player.y and asteroid.colliderect(player):
                        asteroids.remove(asteroid)
                        hit = True
                        break

                if hit:
                    lost_text = Font.render("You Lost!", 1, "white")
                    time_text = Font.render(f"Score: {round(elapsed_time)}", 1, "white")
                    WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2))
                    WIN.blit(time_text, (WIDTH/2 - time_text.get_width()/2, HEIGHT/2 - time_text.get_height()/2 +40))
                    pygame.display.update()
                    pygame.time.delay(500)
                    break

                draw(player, elapsed_time, asteroids)

            pygame.quit()

        if __name__ == "__main__":
            main()


def play_screen1():
    start_button = Button(50, 275, 350, 200, "Play", "blue", easy_button_clicked)
    start_button2 = Button(400, 276.5, 350, 200, "Select a colour!", "red",  color_button_clicked)
    BG2 = pygame.transform.scale(pygame.image.load("BG2.jpg"), (WIDTH,HEIGHT))
    start_text = Font2.render("Avoid the Asteroids!", 1, "white")
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if back_button_rect.collidepoint(mouse_pos):               
                    start_button_clicked()

            
             # Clear screen with black
            
            

            
            start_button.handle_event(event)
            start_button2.handle_event(event)
        screen.blit(BG2, (0, 0))
        pygame.draw.rect(screen, WHITE, back_button_rect, 2)
        screen.blit(text_surface, text_surface_rect)
        WIN.blit(start_text, (WIDTH/2 - start_text.get_width()/2, HEIGHT/3 - start_text.get_height()/2))
        start_button.draw(screen)
        start_button2.draw(screen)

        pygame.display.flip() # Update the display
        






    pygame.quit()

def play_screen2():
    start_button = Button(50, 275, 350, 200, "Play", "blue", normal_button_clicked)
    start_button2 = Button(400, 276.5, 350, 200, "Select a colour!", "red",  color2_button_clicked)
    BG2 = pygame.transform.scale(pygame.image.load("BG2.jpg"), (WIDTH,HEIGHT))
    start_text = Font2.render("Avoid the Asteroids!", 1, "white")
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if back_button_rect.collidepoint(mouse_pos):               
                    start_button_clicked()
            
             # Clear screen with black
            
            

            
            start_button.handle_event(event)
            start_button2.handle_event(event)
            # Handle button clicks
        screen.blit(BG2, (0, 0))
        pygame.draw.rect(screen, WHITE, back_button_rect, 2)
        screen.blit(text_surface, text_surface_rect)
        WIN.blit(start_text, (WIDTH/2 - start_text.get_width()/2, HEIGHT/3 - start_text.get_height()/2))
        start_button.draw(screen)
        start_button2.draw(screen)

        pygame.display.flip() # Update the display






    pygame.quit()

def play_screen3():
    start_button = Button(50, 275, 350, 200, "Play", "blue", hard_button_clicked)
    start_button2 = Button(400, 276.5, 350, 200, "Select a colour!", "red",  color3_button_clicked)
    BG2 = pygame.transform.scale(pygame.image.load("BG2.jpg"), (WIDTH,HEIGHT))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if back_button_rect.collidepoint(mouse_pos):               
                    start_button_clicked()
            
             # Clear screen with black
            
            start_text = Font2.render("Avoid the Asteroids!", 1, "white")

            WIN.blit(start_text, (WIDTH/2 - start_text.get_width()/2, HEIGHT/3 - start_text.get_height()/2))
            start_button.handle_event(event)
            start_button2.handle_event(event)
            # Handle button clicks
        start_text = Font2.render("Avoid the Asteroids!", 1, "white")
        screen.blit(BG2, (0, 0))
        pygame.draw.rect(screen, WHITE, back_button_rect, 2)
        screen.blit(text_surface, text_surface_rect)
        WIN.blit(start_text, (WIDTH/2 - start_text.get_width()/2, HEIGHT/3 - start_text.get_height()/2))
        start_button.draw(screen)
        start_button2.draw(screen)

        pygame.display.flip() # Update the display






    pygame.quit()

home_screen()