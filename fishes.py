import random, pygame

speed = 1
FISH_BLUE = 1
FISH_PINK = 2
image_fish1 = pygame.image.load('sprites/fish/fish blue1.png')
image_fish2 = pygame.image.load('sprites/fish/fish pink1.png')
fish2 = pygame.transform.scale(image_fish2, (image_fish2.get_width() / 2, image_fish2.get_height() / 2))
fish1 = pygame.transform.scale(image_fish1, (image_fish1.get_width() / 2, image_fish1.get_height() / 2))

image_fishs = {FISH_BLUE: fish1, FISH_PINK: fish2}


def constructor(speed_x, speed_y, color):
    angle = random.randint(0, 360)
    fih = {
        'rect_fish': pygame.Rect(300, 300, image_fishs[color].get_width(), image_fishs[color].get_height()),
        'speed_x': speed_x,
        'speed_y': speed_y,
        'angle': angle,
        'color': color,
        'fish_rotated': pygame.transform.rotate(image_fishs[color], angle)
    }
    return fih


def change(fih):
    if fih['rect_fish'].top < 200:
        fih['speed_x'] = random.randint(-speed, speed)
        fih['speed_y'] = speed
        fih['angle'] = random.randint(0, 360)
        fih['fish_rotated'] = pygame.transform.rotate(image_fishs[fih['color']], fih['angle'])
    if fih['rect_fish'].bottom > 600:
        fih['speed_y'] = -speed
        fih['speed_x'] = random.randint(-speed, speed)
        fih['angle'] = random.randint(0, 360)
        fih['fish_rotated'] = pygame.transform.rotate(image_fishs[fih['color']], fih['angle'])
    if fih['rect_fish'].right > 800:
        fih['speed_y'] = random.randint(-speed, speed)
        fih['speed_x'] = -speed
        fih['angle'] = random.randint(0, 360)
        fih['fish_rotated'] = pygame.transform.rotate(image_fishs[fih['color']], fih['angle'])
    if fih['rect_fish'].left < 0:
        fih['speed_y'] = random.randint(-speed, speed)
        fih['speed_x'] = speed
        fih['angle'] = random.randint(0, 360)
        fih['fish_rotated'] = pygame.transform.rotate(image_fishs[fih['color']], fih['angle'])


def swim(f):
    f['rect_fish'].move_ip(f['speed_x'], f['speed_y'])
    change(f)


def draw(screen, fih, mode):
    screen.blit(fih['fish_rotated'], fih['rect_fish'])

    if mode:
        pygame.draw.rect(screen, (100, 19, 10), fih['rect_fish'], 3)
