import pygame, random

import fishes
from fishes import FISH_BLUE, FISH_PINK
mode = False
rect_water = pygame.Rect(1, 200, 800, 400)
fih1 = fishes.constructor( 500,470,1, 1,FISH_BLUE)
#fih2 = fishes.constructor( 400,400,-3, -3,FISH_PINK)
#fih3 = fishes.constructor( 400,500,3, -3,FISH_PINK)
fihs = [fih1, ]


def mod():
    for f in fihs:
        fishes.swim(f)
