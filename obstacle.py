
import pygame
import random

from config import *
from assets import load_image


class Obstacle:
    """A meteor that the player must avoid"""

    def __init__(self, x=None, y=0, size=None):

        if size is None:
            size = random.randint(OBSTACLE_MIN_SIZE, OBSTACLE_MAX_SIZE)

        # Choose a random meteor image
        image_name = random.choice(METEOR_IMAGES)

        self.image = load_image(image_name, size)
        self.original_image = self.image

        # Rotation
        self.angle = 0
        self.rotation_speed = random.uniform(-3, 3)

        # Position
        if x is None:
            x = random.randint(0, WIDTH - self.image.get_width())
            self.rect = self.image.get_rect(bottomleft=(x, 0))
        else:
            self.rect = self.image.get_rect(center=(x, y))

        # Movement speed
        self.speed = random.randint(2, 7)

        # Collision mask
        self.mask = pygame.mask.from_surface(self.image)

    def move(self):
        """Move and rotate the meteor"""

        # Move downwards
        self.rect.y += self.speed

        # Rotate meteor
        self.angle += self.rotation_speed

        self.image = pygame.transform.rotate(
            self.original_image,
            self.angle
        )

        # Keep the meteor centered
        old_center = self.rect.center
        self.rect = self.image.get_rect(center=old_center)

        # Update collision mask
        self.mask = pygame.mask.from_surface(self.image)

    def is_off_screen(self):
        """Check if the meteor has moved off the screen"""
        return self.rect.top > HEIGHT

    def draw(self, surface):
        """Draw the meteor image"""
        surface.blit(self.image, self.rect)

    def split(self):
        """Split the meteor into two smaller meteors"""

        # Small meteors cannot split
        if self.rect.width <= 30:
            return []

        # Calculate the new size
        new_size = max(20, int(self.rect.width * 0.65))

        # Get the original meteor position
        center_x, center_y = self.rect.center

        # Create two smaller meteors
        fragments = [
            Obstacle(
                x=center_x - 15,
                y=center_y,
                size=new_size
            ),
            Obstacle(
                x=center_x + 15,
                y=center_y,
                size=new_size
            )
        ]

        return fragments
