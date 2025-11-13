import pygame
from constants import LINE_WIDTH

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
         # must override
        pass

    def update(self, dt):
        # must override
        pass

    def collides_with(self, other):
        colision_distance = (self.radius / 2) + (other.radius / 2)
        print(colision_distance)
        print(self.position.distance_to(other.position))
        if colision_distance > self.position.distance_to(other.position):
            return True
        else:
            return False