
import pygame
from config import *
from assets import load_image


class EnemyBullet:

    def __init__(self, x, y):

        # Load enemy projectile image
        self.image = load_image("ender.png", 50)

        # Projectile position
        self.rect = self.image.get_rect(
            midtop=(x, y)
        )

        self.speed = 6

    def move(self):
        self.rect.y += self.speed

    def is_off_screen(self):
        return self.rect.top > HEIGHT

    def draw(self, surface):
        surface.blit(self.image, self.rect)
