import random

from circleshape import *
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        # smallest asteroid done
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")

        new_angle_1 = self.velocity.rotate(random.uniform(20, 50))
        new_angle_2 = self.velocity.rotate(-random.uniform(20, 50))

        new_radius = self.radius - ASTEROID_MIN_RADIUS
        child_1 = Asteroid(self.position[0], self.position[1], new_radius)
        child_2 = Asteroid(self.position[0], self.position[1], new_radius)

        child_1.velocity = new_angle_1 * 1.2
        child_2.velocity = new_angle_2 * 1.2