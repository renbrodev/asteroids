import pygame
import sys

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT
from constants import SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from shot import Shot

def main():
    # Initialize pygame modules
    pygame.init()

    # Create an FPS limiter to ensure stable performance
    clock = pygame.time.Clock()
    dt = 0 # as in delta time
    
    # Create GUI window
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Creat groups
    asteroids = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    updatable = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, drawable, updatable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    field = AsteroidField()

    while True:
        
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        
        screen.fill("black") # draw bg
        
        
        for actor in drawable:
          actor.draw(screen)
          
        pygame.display.flip() # refresh
        
        
        # clock.tick(60)
        dt = clock.tick(60) / 1000 # divide by 1000 to have result read as seconds instead of milliseconds...
        updatable.update(dt)

        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

    print(f"Starting Asteroids with pygame version {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
