import pygame
import random

pygame.init()

# Fenster
RESOLUTION = WIDTH, HEIGHT = (1024, 768)
screen = pygame.display.set_mode(RESOLUTION)

# Farbe
red = 1
blue = 1
green = 1
limit = 1
# Player
playerW, playerH = 50,  50
player = pygame.Rect((WIDTH-playerW)//2, (HEIGHT-playerH)//2, playerW, playerH)

clock = pygame.time.Clock()

# Game loop
while True:

    # Event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    
    limit = limit + 1
    
    if limit  >= 60:
        limit = 0
        red = red + random.randint(1, 254)
        blue = blue + random.randint(1, 254)
        green = green + random.randint(1, 254)
        
    
    
    if red >= 255:
        red = 1
    if blue >= 255:
        blue = 1
    if green >= 255:
        green = 1
    
        
    # Rendern
    screen.fill("red")
    pygame.draw.rect(screen, (red, blue, green), player)
    pygame.display.flip()
        
    clock.tick(240)
    


