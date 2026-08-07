import random,pygame
FISH_BLUE = 1
FISH_PINK = 2
image_fish1 = pygame.image.load('sprites/fish/fish blue1.png')
image_fish2 = pygame.image.load('sprites/fish/fish pink1.png')
fish2 = pygame.transform.scale(image_fish2,(image_fish2.get_width()/2,image_fish2.get_height()/2))
fish1 = pygame.transform.scale(image_fish1,(image_fish1.get_width()/2,image_fish1.get_height()/2))
rect_fish1 = pygame.Rect(200, 200, image_fish1.get_width()/2,image_fish1.get_height()/2)
rect_fish2 = pygame.Rect(300, 300, image_fish2.get_width()/2,image_fish2.get_height()/2)
fishs = {FISH_BLUE: rect_fish1, FISH_PINK: rect_fish2}
def change(fih):
    if fih['rect_fish'].top < 200:
        fih['speed_x'] = random.randint(-3, 3)
        fih['speed_y'] = 3
    if fih['rect_fish'].bottom > 600:
        fih['speed_y'] = -3
        fih['speed_x'] = random.randint(-3, 3)
    if fih['rect_fish'].right > 800:
        fih['speed_y'] = random.randint(-3, 3)
        fih['speed_x'] = -3
    if fih['rect_fish'].left < 0:
        fih['speed_y'] = random.randint(-3, 3)
        fih['speed_x'] = 3


def swim(f):
    f['rect_fish'].move_ip(f['speed_x'], f['speed_y'])
    change(f)

def constructor( speed_x, speed_y,color):

    fih = {
        'rect_fish': fishs[color],
        'speed_x': speed_x,
        'speed_y': speed_y,
        'color' : color
    }
    return fih
def draw(screen, fih,mode):
    if fih['color'] == FISH_BLUE:
        screen.blit(fish1, fih['rect_fish'])
    elif fih['color'] == FISH_PINK:
        screen.blit(fish2, fih['rect_fish'])
    if mode:
        pygame.draw.rect(screen, (100, 19, 10), fih['rect_fish'],3)