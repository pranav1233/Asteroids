import pygame # type: ignore
from constants import *
from logger import log_state
from player import *

def main():
    
    x=SCREEN_WIDTH/2
    y=SCREEN_HEIGHT/2

    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player=Player(x,y)

    clock=pygame.time.Clock()
    dt=0.0
    

    while True:
        log_state()
        
        #player.update(dt)
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                return
            
        screen.fill("black")
        player.update(dt)
        player.draw(screen)
        pygame.display.flip()
        
        clock.tick(60)
        dt=clock.tick(60)/1000


if __name__ == "__main__":
    main()
