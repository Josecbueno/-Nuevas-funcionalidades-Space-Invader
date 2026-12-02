import pygame
import random

from config import *
from assets import load_image
from enemy_bullet import EnemyBullet


class Enemy:
    """Enemy spaceship controlled by the game."""

    def __init__(self):
        # Load enemy image
        self.image = load_image("enemy.png", 55)

        # Initial position
        x = random.randint(0, WIDTH - self.image.get_width())
        self.rect = self.image.get_rect(topleft=(x, 30))

        # Horizontal movement
        self.speed = 3
        self.direction = random.choice([-1, 1])

        # Shooting configuration
        self.last_shot_time = 0
        self.shoot_delay = 1800

    def move(self):
        """Move horizontally and bounce at screen edges."""

        self.rect.x += self.speed * self.direction

        if self.rect.right >= WIDTH:
            self.direction = -1

        elif self.rect.left <= 0:
            self.direction = 1

    def shoot(self, now):
        """Shoot a projectile at regular intervals."""

        if now - self.last_shot_time >= self.shoot_delay:
            self.last_shot_time = now

            return EnemyBullet(
                self.rect.centerx,
                self.rect.bottom
            )

        return None

    def draw(self, surface):
        """Draw the enemy spaceship."""
        surface.blit(self.image, self.rect)