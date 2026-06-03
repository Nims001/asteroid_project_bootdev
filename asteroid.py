from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event
import pygame
import random
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius, LINE_WIDTH)

    def update(self,dt):
        self.position += self.velocity*dt

    def split(self,dt):
        self.kill()
        if self.radius == ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20,50)
            #create two new velocity vectors
            #for two new asteroids, and set them
            #to move in opposite directions
            new1 = self.velocity.rotate(angle)
            new2 = self.velocity.rotate(-angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            as1 = Asteroid(self.position[0],self.position[1],new_radius)
            as1.velocity = new1 * 1.2
            as2 = Asteroid(self.position[0],self.position[1],new_radius)
            as2.velocity = new2
