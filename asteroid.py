import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)


    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        new_radius = self.radius - ASTEROID_MIN_RADIUS
        first_splited_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        second_splited_asteroid = Asteroid(self.position.x, self.position.y, new_radius)

        random_angle = random.uniform(20, 50)
        first_splited_asteroid_velocity = 1.2 * self.velocity.rotate(random_angle)
        second_splited_asteroid_velocity = 1.2 * self.velocity.rotate(-random_angle)
        first_splited_asteroid.velocity =  first_splited_asteroid_velocity
        second_splited_asteroid.velocity =  second_splited_asteroid_velocity

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)
