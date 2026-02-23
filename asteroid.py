import pygame, random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if(self.radius <= ASTEROID_MIN_RADIUS):
            return
        log_event("asteroid_split")
        split_angle = random.uniform(20,50)
        asteroid_one_velocity = self.velocity.rotate(split_angle)
        asteroid_two_velocity = self.velocity.rotate(split_angle * -1)
        small_radius = self.radius - ASTEROID_MIN_RADIUS
        astertoid_one = Asteroid(self.position.x, self.position.y, small_radius)
        astertoid_two = Asteroid(self.position.x, self.position.y, small_radius)
        astertoid_one.velocity = asteroid_one_velocity * 1.2
        astertoid_two.velocity = asteroid_two_velocity * 1.2