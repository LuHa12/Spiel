import pygame

pygame.init()

# Fenster
RESOLUTION = (1024, 768)
screen = pygame.display.set_mode(RESOLUTION)

# Player
player = pygame.Rect(0, 0, 100, 100)

# Game loop
while True:

    # Event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
        
        # Rendern
        screen.fill("red")
        pygame.draw.rect(screen, "purple", player)
        pygame.display.flip()


