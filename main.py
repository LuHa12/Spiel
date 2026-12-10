import pygame

pygame.init()

RESOLUTION = (1024, 768)
pygame.display.set_mode(RESOLUTION)

while True:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            exit()