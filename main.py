import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    pygame.time.Clock()
    dt: float = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable = pygame.sprite.Group() # type: ignore
    drawable = pygame.sprite.Group() # type: ignore
    Player.containers = (updatable, drawable)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        dt = pygame.time.Clock().tick(60) / 1000
        updatable.update(dt)
        for item in drawable: # type: ignore
            item.draw(screen) # type: ignore
        pygame.display.flip()


if __name__ == "__main__":
    main()
