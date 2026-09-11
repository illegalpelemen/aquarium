import random, pygame, math_utils

speed = 1
FISH_BLUE = 1
FISH_PINK = 2
image_fish1 = pygame.image.load('sprites/fish/fish blue1.png')
image_fish2 = pygame.image.load('sprites/fish/fish pink1.png')
fish2 = pygame.transform.scale(image_fish2, (image_fish2.get_width() / 2, image_fish2.get_height() / 2))
fish1 = pygame.transform.scale(image_fish1, (image_fish1.get_width() / 2, image_fish1.get_height() / 2))

image_fishs = {FISH_BLUE: fish1, FISH_PINK: fish2}


def constructor(x, y, speed_x, speed_y, color):
    angle = 0
    fih = {
        'rect_fish': pygame.Rect(x, y, image_fishs[color].get_width(), image_fishs[color].get_height()),
        'speed_x': speed_x,
        'speed_y': speed_y,
        'angle': angle,
        'color': color,
        'fish_rotated': pygame.transform.rotate(image_fishs[color], angle)
    }
    return fih


def change(fih):
    fish_center = fih['fish_rotated'].get_rect().center

    old_angle = fih['angle']
    if fih['rect_fish'].top < 200:
        fih['speed_x'] = random.randint(-speed, speed)
        fih['speed_y'] = speed
        fih['angle'] = math_utils.get_angle_by_point(fish_center, [fih['speed_x'], fih['speed_y']]) + 90

    if fih['rect_fish'].bottom > 600:
        fih['speed_y'] = -speed
        fih['speed_x'] = random.randint(-speed, speed)
        fih['angle'] = math_utils.get_angle_by_point(fish_center, [fih['speed_x'], fih['speed_y']]) + 90

    if fih['rect_fish'].right > 800:
        fih['speed_y'] = random.randint(-speed, speed)
        fih['speed_x'] = -speed
        fih['angle'] = math_utils.get_angle_by_point(fish_center, [fih['speed_x'], fih['speed_y']]) + 90

    if fih['rect_fish'].left < 0:
        fih['speed_y'] = random.randint(-speed, speed)
        fih['speed_x'] = speed
        fih['angle'] = math_utils.get_angle_by_point(fish_center, [fih['speed_x'], fih['speed_y']]) + 90
    if old_angle != fih['angle']:
        fih['fish_rotated'] =  pygame.transform.rotate(image_fishs[fih['color']],fih['angle'])
        rect_rotate = fih['fish_rotated'].get_rect()
        rect_rotate.center = fih['rect_fish'].center
        fih['rect_fish'] =  rect_rotate

    print(fih['angle'])
def swim(f):
    f['rect_fish'].move_ip(f['speed_x'], f['speed_y'])
    change(f)


def draw(screen, fih, mode):
    screen.blit(fih['fish_rotated'], fih['rect_fish'])

    if mode:
        rect_fish_rotated = pygame.Rect(fih['rect_fish'].x, fih['rect_fish'].y, fih['fish_rotated'].get_width(),
                                        fih['fish_rotated'].get_height())
        pygame.draw.rect(screen, (100, 19, 10), fih['rect_fish'], 3)
        pygame.draw.rect(screen, (200, 19, 100), rect_fish_rotated, 3)
