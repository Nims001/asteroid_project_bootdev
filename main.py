from asteroid import Asteroid
from asteroidfield import AsteroidField
import constants
import pygame  
import sys
from logger import log_state, log_event
from constants import *
from player import Player
from shot import Shot 
def main():
    print(f"Starting Asteroids with pygame version:{pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0
    x = SCREEN_WIDTH/2
    y = SCREEN_HEIGHT/2
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    #Classname.containers ensures that each isntance of the class is added to these groups upon creation
    Player.containers = (updatable,drawable)
    Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots,drawable,updatable)
    asterfield = AsteroidField()
    player = Player(x,y)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0,0,0,1))
        #NOTE: draw player right after screen file before we flip the display if i flip the display and then draw then it won't show
        
        
        updatable.update(dt)
        for a in asteroids:
            if a.collides_with(player):
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()
            for s in shots:
                if s.collides_with(a):
                    log_event("asteroid_shot")
                    s.kill()
                    a.split(dt)

                    #kill method is built in feature of pygame sprites, it removes the killed object (not just that one instance of the class) from all it's groups so that the engine stops updating and drawing it 
        for d in drawable:
            d.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)/1000
        print(dt)
if __name__ == "__main__":
    main()
