
import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, PLAYER_RADIUS, PLAYER_SHOT_SPEED, PLAYER_TURN_SPEED,PLAYER_SPEED
from shot import Shot

class Player(CircleShape):
    def __init__(self,x,y) -> None:
        super().__init__(x,y,PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0

# in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self,screen:pygame.Surface):
        triangle = self.triangle()
        pygame.draw.polygon(screen,"white",triangle,LINE_WIDTH)

    def rotate(self,dt):
        self.rotation += PLAYER_TURN_SPEED*dt

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)     # ?
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
            self.cooldown -= dt

    def move(self,dt):
        #start with a unit vector
        unit_vector = pygame.Vector2(0, 1)
        #rotate the vector to the direction our triangle is facign right now
        rotated_vector = unit_vector.rotate(self.rotation)

        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector   

    def shoot(self):
        if self.cooldown < 0:
            self.cooldown = 0.3
            shot = Shot(self.position[0],self.position[1])
            #started with a unit vector
            unit_vector = pygame.Vector2(0,1)
            #rotated it to the direction player is facing right now
            rotated_vector = unit_vector.rotate(self.rotation)
            #scaled the vector by the shot speed to make it go fast
            rotated_vector *= PLAYER_SHOT_SPEED
            #set the velocity of our vector to the rotated vector (unit vector rotated * speed of shot = shot's final velocity with direction)
            shot.velocity = rotated_vector
            #now how will this created shot move?
           # shot module has an update function like other classes
           # it's position gets updated each delta time by it's velocity (velocity value is same, it's direction is only changing each time and its original)
          #poistion will start from where the triangle currently is
          #in main.py we have grouped shots to updateable and when we run update on the group, when new frame is rendered the position comes updated for the shot
