import pygame, model

import fishes

screen = pygame.display.set_mode((800, 600))


def vew():
    screen.fill((153, 153, 203))
    pygame.draw.rect(screen, (41, 197, 100), model.rect_water)
    for fih in model.fihs:
        fishes.draw(screen, fih,model.mode)

    pygame.display.flip()
