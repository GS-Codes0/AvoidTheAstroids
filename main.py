import pygame
import time
import random
import sys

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
button_width2 = 200
button_height2 = 100

rect_x = 300
rect_y = 200
rect_width = 200
rect_height = 150

font = pygame.font.SysFont("timesnewroman", 30)
Font2 = pygame.font.SysFont("timesnewroman", 80) 
Font4 = pygame.font.SysFont("timesnewroman", 50) 
Font3 = pygame.font.Font(None, 30)
Font8 = pygame.font.SysFont("timesnewroman", 40)
Font10 = pygame.font.SysFont(None, 40)
text_colour = (255,255,255)
player_colour = "white"
rect_colour = RED
Font9 = pygame.font.SysFont(None, 60)
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Avoid the asteroids!")

red_button_rect = pygame.Rect(50, 50, button_width, button_height)
orange_button_rect = pygame.Rect(50, 50 + button_height + button_spacing, button_width, button_height)
yellow_button_rect = pygame.Rect(50, 50 + 2 * (button_height + button_spacing), button_width, button_height)
green_button_rect = pygame.Rect(50, 260, button_width, button_height)
blue_button_rect = pygame.Rect(50, 330, button_width, button_height)
purple_button_rect = pygame.Rect(50, 400, button_width, button_height)
back_button_rect = pygame.Rect(50,500,button_width, button_height )
back_button_rect2 = pygame.Rect(295,450,button_width2, button_height2 )
exit_button = pygame.Rect(890,10,button_width, button_height )
exit_button2 = pygame.Rect(690,10,button_width, button_height )
#home screen
start_button = pygame.Rect(50, 275, 350, 200)
start_button2 = pygame.Rect(400, 275, 350, 200)
my_button = pygame.Rect(50, 275, 200, 200,) #"Easy!", "blue", button_clicked)
my_button2 = pygame.Rect(300, 275, 200, 200,)#"Normal!", "Green", button_clicked2)
my_button3 = pygame.Rect(550, 275, 200, 200,) #"Hard!", "red", button_clicked3)
play_button = pygame.Rect(300,480 +5,button_width2 ,button_height2)
play_button2 = pygame.Rect(300,480 + 5,button_width2 ,button_height2)
play_button3 = pygame.Rect(300,480 + 5 ,button_width2 ,button_height2)

back_button_rect4 = pygame.Rect(505,450,button_width2, button_height2 )
button_visible = True
text_content = "Back"
text_content2 = "Colours:"
text_content3 = "Difficulties:"
text_content4 = "Play"
text_content5 = "Again"
text_content6 = "Exit"
text_content7 = "Home"    
# home screen
start_button_content = "Difficulties"
start_button_content2 = "Colours"
difficulty_content = "Easy"
difficulty_content2 = "Normal"
difficulty_content3 = "Hard"

text_surface = font.render(text_content, True, WHITE)
text_surface2 = Font2.render(text_content2, True, WHITE)
text_surface3 = Font2.render(text_content3, True, WHITE)
text_surface5 = Font4.render(text_content5, True, WHITE)
text_surface6 = Font4.render(text_content6, True, WHITE)
text_surface7 = Font4.render(text_content7, True, WHITE)
#home screen
text_surface4 = Font4.render(text_content4, True, WHITE)
text_surface8 = Font9.render(start_button_content, True, WHITE)
text_surface9 = Font9.render(start_button_content2, True, WHITE)

text_surface10 = Font10.render(difficulty_content,True, WHITE)
text_surface11 = Font10.render(difficulty_content2,True, WHITE)
text_surface12 = Font10.render(difficulty_content3,True, WHITE)

rectangle = pygame.Rect(rect_x, rect_y, rect_width, rect_height)

text_surface_rect = text_surface.get_rect(center=back_button_rect.center)
text_surface_rect2 = text_surface4.get_rect(center=(back_button_rect2.centerx , back_button_rect2.centery - 20))
text_surface_rect3 = text_surface5.get_rect(center=(back_button_rect2.centerx , back_button_rect2.centery + 15))
text_surface_rect4 = text_surface6.get_rect(center=exit_button.center)
text_surface_rect5 = text_surface7.get_rect(center=back_button_rect4.center)
text_surface_rect6 = text_surface6.get_rect(center = exit_button2.center)
text_surface_rect8 = text_surface8.get_rect(center = start_button.center)
text_surface_rect9 = text_surface9.get_rect(center = start_button2.center)

play_button_rect = text_surface4.get_rect(center = (play_button.centerx, play_button.centery - 20))
play_button_rect2 = text_surface4.get_rect(center = (play_button.centerx, play_button.centery - 20))
play_button_rect3 = text_surface4.get_rect(center = (play_button.centerx, play_button.centery - 20))

difficulty_rect = text_surface10.get_rect(center = my_button.center)
difficulty_rect2 = text_surface11.get_rect(center = my_button2.center)
difficulty_rect3 = text_surface12.get_rect(center = my_button3.center)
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

def say_difficulty(new_difficulty):
    global difficulty  # Declare as global to modify the global variable
    difficulty = new_difficulty

player_colour = "white"
def exit():
    pygame.quit()
    sys.exit()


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
                elif exit_button2.collidepoint(mouse_pos):
                    exit()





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
        pygame.draw.rect(screen, WHITE, exit_button2, 2)
        screen.blit(text_surface6, text_surface_rect6)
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
                elif exit_button2.collidepoint(mouse_pos):               
                    exit()




        # Drawing
        screen.blit(BG2, (0, 0))  # blit backround

        # Draw the rectangle with the current color
        pygame.draw.rect(screen, rect_colour, rectangle)
        pygame.draw.rect(screen, WHITE, exit_button2, 2)
        screen.blit(text_surface6, text_surface_rect6)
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
        pygame.draw.rect(screen, WHITE, exit_button2, 2 )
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
                elif exit_button2.collidepoint(mouse_pos):
                    exit()





        # Drawing
        screen.blit(BG2, (0, 0))  # blit backround

        # Draw the rectangle with the current color
        pygame.draw.rect(screen, rect_colour, rectangle)


        pygame.draw.rect(screen, WHITE, back_button_rect, 2)
        screen.blit(text_surface, text_surface_rect)
        #screen.blit(text_surface2, (275,75))
        screen.blit(text_surface6, text_surface_rect6)
        screen.blit(text_surface2, (WIDTH/2 - text_surface2.get_width()/2, HEIGHT/5 - text_surface2.get_height()/2))
        # Draw the color change buttons
        pygame.draw.rect(screen, RED, red_button_rect)
        pygame.draw.rect(screen, WHITE, exit_button2, 2)
        pygame.draw.rect(screen, ORANGE, orange_button_rect)
        pygame.draw.rect(screen, YELLOW, yellow_button_rect)
        pygame.draw.rect(screen, GREEN, green_button_rect)
        pygame.draw.rect(screen, BLUE, blue_button_rect)
        pygame.draw.rect(screen, PURPLE, purple_button_rect)

        # Update the display
        pygame.display.flip()

    # Quit Pygame
    pygame.quit()
    
#add word under play based on difficulty-done -change font size
#high score feuture




def start_button_clicked():
    def button_clicked():
        play_screen1()
    def button_clicked2():#normal mode code
        play_screen2()
    def button_clicked3():#hard mode code
        play_screen3()


    my_button = pygame.Rect(50, 275, 200, 200,) #"Easy!", "blue", button_clicked)
    my_button2 = pygame.Rect(300, 275, 200, 200,)#"Normal!", "Green", button_clicked2)
    my_button3 = pygame.Rect(550, 275, 200, 200,) #"Hard!", "red", button_clicked3)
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
                if exit_button2.collidepoint(mouse_pos):
                    exit()
                if my_button.collidepoint(mouse_pos):
                    say_difficulty("Easy")
                    button_clicked()
                if my_button2.collidepoint(mouse_pos):
                    say_difficulty("Normal")
                    button_clicked2()
                if my_button3.collidepoint(mouse_pos):
                    say_difficulty("Hard")
                    button_clicked3()
                
            
        screen.blit(BG2, (0, 0))

        pygame.draw.rect(screen, BLUE, my_button)
        screen.blit(text_surface10, difficulty_rect)
        pygame.draw.rect(screen, GREEN, my_button3)
        screen.blit(text_surface12, difficulty_rect3)
        pygame.draw.rect(screen, RED, my_button2)
        screen.blit(text_surface11, difficulty_rect2)

        pygame.draw.rect(screen, WHITE, exit_button2, 2)
        screen.blit(text_surface6, text_surface_rect6)
        pygame.draw.rect(screen, WHITE, back_button_rect, 2)
        
        screen.blit(text_surface, text_surface_rect)
        screen.blit(text_surface3, (WIDTH/2 - text_surface3.get_width()/2, HEIGHT/3 - text_surface3.get_height()/2))  # Handle button clicks
              # Handle button clicks

         # Draw the button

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
                    pygame.display.flip()
                elif green_button_rect.collidepoint(mouse_pos):
                    change_rect_color(GREEN)
                    pygame.display.flip()
                elif blue_button_rect.collidepoint(mouse_pos):
                    change_rect_color(BLUE)
                    pygame.display.flip()
                elif orange_button_rect.collidepoint(mouse_pos):
                    change_rect_color(ORANGE)
                    pygame.display.flip()
                elif yellow_button_rect.collidepoint(mouse_pos):
                    change_rect_color(YELLOW)  
                    pygame.display.flip() 
                elif purple_button_rect.collidepoint(mouse_pos):
                    change_rect_color(PURPLE)
                    pygame.display.flip()
                elif back_button_rect.collidepoint(mouse_pos):               
                    home_screen()
                    
                elif exit_button2.collidepoint(mouse_pos):
                    exit()




        # Drawing
        screen.blit(BG2, (0, 0))  # blit backround

        # Draw the rectangle with the current color
        pygame.draw.rect(screen, rect_colour, rectangle)
        pygame.draw.rect(screen, RED, exit_button2, 2)
        screen.blit(text_surface6, text_surface_rect6)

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


def easy_button_clicked():
        
        WIDTH, HEIGHT = 1000, 800
        WIN = pygame.display.set_mode((WIDTH,HEIGHT))
        pygame.display.set_caption("Avoid the Asteroids!")
        BG = pygame.transform.scale(pygame.image.load("bg.jpeg"), (WIDTH,HEIGHT))
        BG2 = pygame.transform.scale(pygame.image.load("BG2.jpg"), (WIDTH,HEIGHT))
        PLAYER_WIDTH=40
        PLAYER_HEIGHT=40
        PLAYER_VEL = 5
        

        ASTEROID_WIDTH = 20
        ASTEROID_HEIGHT = 30
        ASTEROID_VEL = 3

        Font = pygame.font.SysFont("timesnewroman", 40)
        font7 = pygame.font.SysFont("timesnewroman", 150)
        font8 = pygame.font.SysFont("timesnewroman", 130)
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
                                   
                    lost_text = font7.render("You Lost!", 1, "white")
                    time_text = font8.render(f"Score: {round(elapsed_time)}", 1, "white")
                    pygame.init()
                    running = True
                    while running:
                        for event in pygame.event.get():
                            if event.type == pygame.QUIT:
                                running = False
                            
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                mouse_pos = event.pos
                                if back_button_rect2.collidepoint(mouse_pos):               
                                    main() 
                                if back_button_rect4.collidepoint(mouse_pos):               
                                    home_screen()
                                if exit_button.collidepoint(mouse_pos):               
                                    exit()
                        screen.blit(BG, (0 ,0))
                        WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2 - 200))
                        WIN.blit(time_text, (WIDTH/2 - time_text.get_width()/2, HEIGHT/2 - time_text.get_height()/2 - 75))
                        #pygame.draw.rect(screen, WHITE, exit_button, 2)
                        pygame.draw.rect(screen, WHITE, back_button_rect4, 2)
                        pygame.draw.rect(screen, WHITE, back_button_rect2, 2)
                        pygame.draw.rect(screen, WHITE, exit_button, 2)
                        screen.blit(text_surface6, text_surface_rect4)
                        screen.blit(text_surface7, text_surface_rect5)
                        screen.blit(text_surface4, text_surface_rect2)
                        screen.blit(text_surface5, text_surface_rect3)
                        pygame.display.flip()
                        
                        
                        pygame.display.flip()

                        
                        
                            

                        

                draw(player, elapsed_time, asteroids)

            pygame.quit()

        if __name__ == "__main__":
            main()


def normal_button_clicked():
        
        WIDTH, HEIGHT = 1000, 800
        WIN = pygame.display.set_mode((WIDTH,HEIGHT))
        pygame.display.set_caption("Avoid the Asteroids!")
        BG = pygame.transform.scale(pygame.image.load("bg.jpeg"), (WIDTH,HEIGHT))

        PLAYER_WIDTH=40
        PLAYER_HEIGHT=40
        PLAYER_VEL = 5

        ASTEROID_WIDTH = 30
        ASTEROID_HEIGHT = 40
        ASTEROID_VEL = 3

        Font = pygame.font.SysFont("timesnewroman", 40)
        font7 = pygame.font.SysFont("timesnewroman", 150)
        font8 = pygame.font.SysFont("timesnewroman", 130)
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
                    MY_CUSTOM_EVENT = pygame.USEREVENT + 1

                    # Schedule MY_CUSTOM_EVENT to occur after 2000 milliseconds (2 seconds)
                    pygame.time.set_timer(MY_CUSTOM_EVENT, 5000)                        
                    lost_text = font7.render("You Lost!", 1, "white")
                    time_text = font8.render(f"Score: {round(elapsed_time)}", 1, "white")
                    pygame.init()
                    running = True
                    while running:
                        for event in pygame.event.get():
                            if event.type == pygame.QUIT:
                                running = False
                            
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                mouse_pos = event.pos
                                if back_button_rect2.collidepoint(mouse_pos):               
                                    main() 
                                if back_button_rect4.collidepoint(mouse_pos):               
                                    home_screen()
                                if exit_button.collidepoint(mouse_pos):               
                                    exit()
                        screen.blit(BG, (0 ,0))
                        WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2 - 200))
                        WIN.blit(time_text, (WIDTH/2 - time_text.get_width()/2, HEIGHT/2 - time_text.get_height()/2 - 75))
                        #pygame.draw.rect(screen, WHITE, exit_button, 2)
                        pygame.draw.rect(screen, WHITE, back_button_rect4, 2)
                        pygame.draw.rect(screen, WHITE, back_button_rect2, 2)
                        pygame.draw.rect(screen, WHITE, exit_button, 2)
                        screen.blit(text_surface6, text_surface_rect4)
                        screen.blit(text_surface7, text_surface_rect5)
                        screen.blit(text_surface4, text_surface_rect2)
                        screen.blit(text_surface5, text_surface_rect3)
                        pygame.display.flip()
                        
                        #screen.blit(BG, (0 ,0))
                        #WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2))
                        #WIN.blit(time_text, (WIDTH/2 - time_text.get_width()/2, HEIGHT/2 - time_text.get_height()/2 +40))
                    
                        #pygame.draw.rect(screen, WHITE, back_button_rect, 2)
                        #screen.blit(text_surface, text_surface_rect)
                        pygame.display.flip()
                        
                        #screen.blit(BG, (0 ,0))
                        #WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2))
                        #WIN.blit(time_text, (WIDTH/2 - time_text.get_width()/2, HEIGHT/2 - time_text.get_height()/2 +40))
                    
                        #pygame.draw.rect(screen, WHITE, back_button_rect, 2)
                        #screen.blit(text_surface, text_surface_rect)
                        pygame.display.flip()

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

        ASTEROID_WIDTH = 40
        ASTEROID_HEIGHT = 50
        ASTEROID_VEL = 3

        Font = pygame.font.SysFont("timesnewroman", 40)
        font7 = pygame.font.SysFont("timesnewroman", 150)
        font8 = pygame.font.SysFont("timesnewroman", 130)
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
                    MY_CUSTOM_EVENT = pygame.USEREVENT + 1

                    # Schedule MY_CUSTOM_EVENT to occur after 2000 milliseconds (2 seconds)
                    pygame.time.set_timer(MY_CUSTOM_EVENT, 5000)                        
                    lost_text = font7.render("You Lost!", 1, "white")
                    time_text = font8.render(f"Score: {round(elapsed_time)}", 1, "white")
                    pygame.init()
                    running = True
                    while running:
                        for event in pygame.event.get():
                            if event.type == pygame.QUIT:
                                running = False
                            
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                mouse_pos = event.pos
                                if back_button_rect2.collidepoint(mouse_pos):               
                                    main() 
                                if back_button_rect4.collidepoint(mouse_pos):               
                                    home_screen()
                                if exit_button.collidepoint(mouse_pos):               
                                    exit()
                        screen.blit(BG, (0 ,0))
                        WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2 - 200))
                        WIN.blit(time_text, (WIDTH/2 - time_text.get_width()/2, HEIGHT/2 - time_text.get_height()/2 - 75))
                        #pygame.draw.rect(screen, WHITE, exit_button, 2)
                        pygame.draw.rect(screen, WHITE, back_button_rect4, 2)
                        pygame.draw.rect(screen, WHITE, back_button_rect2, 2)
                        pygame.draw.rect(screen, WHITE, exit_button, 2)
                        screen.blit(text_surface6, text_surface_rect4)
                        screen.blit(text_surface7, text_surface_rect5)
                        screen.blit(text_surface4, text_surface_rect2)
                        screen.blit(text_surface5, text_surface_rect3)
                        pygame.display.flip()
                        
                        #screen.blit(BG, (0 ,0))
                        #WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2))
                        #WIN.blit(time_text, (WIDTH/2 - time_text.get_width()/2, HEIGHT/2 - time_text.get_height()/2 +40))
                    
                        #pygame.draw.rect(screen, WHITE, back_button_rect, 2)
                        #screen.blit(text_surface, text_surface_rect)
                        pygame.display.flip()
                        
                        #screen.blit(BG, (0 ,0))
                        #WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2))
                        #WIN.blit(time_text, (WIDTH/2 - time_text.get_width()/2, HEIGHT/2 - time_text.get_height()/2 +40))
                    
                        #pygame.draw.rect(screen, WHITE, back_button_rect, 2)
                        #screen.blit(text_surface, text_surface_rect)
                        pygame.display.flip()

                draw(player, elapsed_time, asteroids)

            pygame.quit()

        if __name__ == "__main__":
            main()





def home_screen():
    WIDTH, HEIGHT = 800,600
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    WIN = pygame.display.set_mode((WIDTH, HEIGHT))
    #start_button = Button(50, 275, 350, 200, "Select your Difficulty!", "blue", start_button_clicked)
    #start_button2 = Button(400, 276.5, 350, 200, "Select a colour!", "red",  start_button2_clicked)
    BG2 = pygame.transform.scale(pygame.image.load("BG2.jpg"), (WIDTH,HEIGHT))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if exit_button2.collidepoint(mouse_pos):
                    exit()
                if start_button.collidepoint(mouse_pos):
                    start_button_clicked()
                if start_button2.collidepoint(mouse_pos):
                    start_button2_clicked() 
            
            
            # Handle button clicks

        screen.blit(BG2, (0, 0))
             # Clear screen with black
            
        start_text = Font2.render("Avoid the Asteroids!", 1, "white")
        pygame.draw.rect(screen, BLUE, start_button, 4)
        screen.blit(text_surface8, text_surface_rect8)
        pygame.draw.rect(screen, rect_colour, start_button2, 4)
        screen.blit(text_surface9, text_surface_rect9)
        WIN.blit(start_text, (WIDTH/2 - start_text.get_width()/2, HEIGHT/3 - start_text.get_height()/2))
        pygame.draw.rect(screen, WHITE,exit_button2, 2)
        screen.blit(text_surface6, text_surface_rect6)
        

        pygame.display.flip() # Update the display






    pygame.quit()

def play_screen1():
    #start_button = Button(50, 275, 350, 200, "Play", "blue", easy_button_clicked)
    #start_button2 = Button(400, 276.5, 350, 200, "Select a colour!", "red",  color_button_clicked)
    BG2 = pygame.transform.scale(pygame.image.load("BG2.jpg"), (WIDTH,HEIGHT))
    start_text = Font2.render("Avoid the Asteroids!", 1, "white")
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if play_button3.collidepoint(mouse_pos):               
                    
                    easy_button_clicked()
                if exit_button2.collidepoint(mouse_pos):
                    exit()
                if start_button.collidepoint(mouse_pos):
                    start_button_clicked()
                if start_button2.collidepoint(mouse_pos):
                    color_button_clicked()

            
            

            
        screen.blit(BG2, (0, 0))
        easy_surface = Font4.render(difficulty,True, WHITE)
        easy_surface_rect = easy_surface.get_rect(center = (play_button.centerx, play_button.centery + 15))
        screen.blit(easy_surface, easy_surface_rect)

        
        pygame.draw.rect(screen, WHITE, play_button, 2)
        screen.blit(text_surface4, play_button_rect3)
        pygame.draw.rect(screen, BLUE, start_button, 4)
        screen.blit(text_surface8, text_surface_rect8)
        pygame.draw.rect(screen, rect_colour, start_button2, 4)
        screen.blit(text_surface9, text_surface_rect9)
        pygame.draw.rect(screen, WHITE, exit_button2, 2)
        screen.blit(text_surface6, text_surface_rect6)
        WIN.blit(start_text, (WIDTH/2 - start_text.get_width()/2, HEIGHT/3 - start_text.get_height()/2))
        #start_button.draw(screen)
        #start_button2.draw(screen)

        pygame.display.flip() # Update the display
        






    pygame.quit()

def play_screen2():
    #start_button = Button(50, 275, 350, 200, "Play", "blue", normal_button_clicked)
    #start_button2 = Button(400, 276.5, 350, 200, "Select a colour!", "red",  color2_button_clicked)
    BG2 = pygame.transform.scale(pygame.image.load("BG2.jpg"), (WIDTH,HEIGHT))
    start_text = Font2.render("Avoid the Asteroids!", 1, "white")
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if play_button2.collidepoint(mouse_pos):               
                    normal_button_clicked()
                if exit_button2.collidepoint(mouse_pos):               
                    exit()
                if start_button.collidepoint(mouse_pos):
                    start_button_clicked()
                if start_button2.collidepoint(mouse_pos):
                    color2_button_clicked()
             
            
            

            
            
        screen.blit(BG2, (0, 0))
        normal_surface = Font4.render(difficulty,True, WHITE)
        normal_surface_rect = normal_surface.get_rect(center = (play_button.centerx, play_button.centery + 15))
        screen.blit(normal_surface, normal_surface_rect)
        pygame.draw.rect(screen, WHITE, play_button2, 2)
        screen.blit(text_surface4, play_button_rect2)
        pygame.draw.rect(screen, BLUE, start_button, 4)

        screen.blit(text_surface8, text_surface_rect8)
        pygame.draw.rect(screen, rect_colour, start_button2, 4)
        screen.blit(text_surface9, text_surface_rect9)

        pygame.draw.rect(screen, WHITE, exit_button2, 2)
        WIN.blit(text_surface6, text_surface_rect6) 

        WIN.blit(start_text, (WIDTH/2 - start_text.get_width()/2, HEIGHT/3 - start_text.get_height()/2))
        #start_button.draw(screen)
        #start_button2.draw(screen)
        pygame.display.flip() # Update the display






    pygame.quit()

def play_screen3():
    #start_button = Button(50, 275, 350, 200, "Play", "blue", hard_button_clicked)
    #start_button2 = Button(400, 276.5, 350, 200, "Select a colour!", "red",  color3_button_clicked)
    start_text = Font2.render("Avoid the Asteroids!", 1, "white")
    BG2 = pygame.transform.scale(pygame.image.load("BG2.jpg"), (WIDTH,HEIGHT))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if play_button.collidepoint(mouse_pos):               
                    hard_button_clicked()
                if exit_button2.collidepoint(mouse_pos):               
                    exit()
                if start_button.collidepoint(mouse_pos):
                    start_button_clicked()
                if start_button2.collidepoint(mouse_pos):
                    color3_button_clicked()
             
            
            

            
            
        screen.blit(BG2, (0, 0))
        hard_surface = Font4.render(difficulty,True, WHITE)
        hard_surface_rect = hard_surface.get_rect(center = (play_button.centerx, play_button.centery + 15))
        screen.blit(hard_surface, hard_surface_rect)
        pygame.draw.rect(screen, WHITE, play_button, 2)
        screen.blit(text_surface4, play_button_rect)
        pygame.draw.rect(screen, BLUE, start_button, 4)
        screen.blit(text_surface8, text_surface_rect8)
        pygame.draw.rect(screen, rect_colour, start_button2, 4)
        screen.blit(text_surface9, text_surface_rect9)
        pygame.draw.rect(screen, WHITE, exit_button2, 2)
        screen.blit(text_surface6, text_surface_rect6)

        WIN.blit(start_text, (WIDTH/2 - start_text.get_width()/2, HEIGHT/3 - start_text.get_height()/2))
        #start_button.draw(screen)
        #start_button2.draw(screen)
        pygame.display.flip() # Update the display






    pygame.quit()

home_screen()