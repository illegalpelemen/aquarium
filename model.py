import pygame, random

rect_water = pygame.Rect(1, 200, 800, 400)
fih1 = {
    'rect_fish': pygame.Rect(200, 200, 80, 60),
    'speed_x': 3,
    'speed_y': 3}
fih2 =  {
    'rect_fish': pygame.Rect(300, 300, 80, 60),
    'speed_x': -3,
    'speed_y': -3}
fihs = [fih1, fih2]


def mod():
    for f in fihs:
        f['rect_fish'].move_ip(f['speed_x'], f['speed_y'])
    # change()


def change():
    global rect_fish, speed_y, speed_x
    if rect_fish.top < 200:
        speed_x = random.randint(-3, 3)
        speed_y = 3
    if rect_fish.bottom > 600:
        speed_y = -3
        speed_x = random.randint(-3, 3)
    if rect_fish.right > 800:
        speed_y = random.randint(-3, 3)
        speed_x = -3
    if rect_fish.left < 0:
        speed_y = random.randint(-3, 3)
        speed_x = 3
