import pygame

pygame.init()

# Fenster
RESOLUTION = WIDTH, HEIGHT = (1024, 768)
screen = pygame.display.set_mode(RESOLUTION)

# Player
playerW, playerH = 50,  50
player = pygame.Rect((WIDTH-playerW)//2, (HEIGHT-playerH)//2, playerW, playerH)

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


