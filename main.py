import pygame
from player import *
from constants import SCREEN_HEIGHT
from constants import SCREEN_WIDTH
from logger import log_state

def main():
    # Initialize pygame modules
    pygame.init()

    # Create an FPS limiter to ensure stable performance
    clock = pygame.time.Clock()
    dt = 0 # as in delta time
    
    # Create GUI window
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Player.containers = (updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:

        
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        
        screen.fill("black") # draw bg
        
        updatable.update(dt)
        for actor in drawable:
          actor.draw(screen)
          
        pygame.display.flip() # refresh
        
        
        clock.tick(60)
        dt = clock.tick(60) / 1000 # divide by 1000 to have result read as seconds instead of milliseconds...


    print(f"Starting Asteroids with pygame version {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
