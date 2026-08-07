import pygame, model


def control():
    a = pygame.event.get()
    for event in a:
        if event.type == pygame.QUIT:
            exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                model.mode = not model.mode