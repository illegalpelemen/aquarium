import pygame, model


def control():
    a = pygame.event.get()
    for event in a:
        if event.type == pygame.QUIT:
            exit()