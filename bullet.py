import pygame
from config import *
from assets import load_image


class Bullet:

    def __init__(self, x, y):

        # Load projectile image
        self.image = load_image("flecha.png", 25)

        # Projectile position
        self.rect = self.image.get_rect(
            midbottom=(x, y)
        )

        self.speed = 10

    def move(self):
        self.rect.y -= self.speed

    def is_off_screen(self):
        return self.rect.bottom < 0

    def draw(self, surface):
        surface.blit(self.image, self.rect)