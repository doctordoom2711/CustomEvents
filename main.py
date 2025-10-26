import pygame
from pygame.locals import *

pygame.init()
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Sprite Color Change")
CHANGE_COLOR_EVENT = USEREVENT + 1

class ColorSprite(pygame.sprite.Sprite):
    def __init__(self, color, pos):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=pos)

    def change_color(self, new_color):
        self.image.fill(new_color)

sprite1 = ColorSprite((255, 0, 0), (100, 150))
sprite2 = ColorSprite((0, 0, 255), (300, 150))
all_sprites = pygame.sprite.Group(sprite1, sprite2)

running = True
while running:
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False
        elif event.type == KEYDOWN and event.key == K_SPACE:
            pygame.event.post(pygame.event.Event(CHANGE_COLOR_EVENT))
        elif event.type == CHANGE_COLOR_EVENT:
            sprite1.change_color((0, 255, 0))
            sprite2.change_color((255, 255, 0))

    screen.fill((30, 30, 30))
    all_sprites.draw(screen)
    pygame.display.flip()

pygame.quit()