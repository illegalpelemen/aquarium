import pygame , model
screen = pygame.display.set_mode((800,600))
image_fish1 = pygame.image.load('sprites/fish/fish blue1.png')
fish1 = pygame.transform.scale(image_fish1,(80,60))

def vew():
    screen.fill((153,153,203))
    pygame.draw.rect(screen, (41,197,100),model.rect_water)
    for fish in model.fihs:
        screen.blit(fish1,fish['rect_fish'])
    pygame.display.flip()