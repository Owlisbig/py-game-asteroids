import pygame
from constants import *
from logger import log_state
from logger import log_event
from player import *
from asteroidfield import *
import sys
from shot import *

def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    field = AsteroidField()
    player_dude = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    while True:
        log_state()
        updatable.update(dt)
        for i in asteroids:
            if i.collides_with(player_dude):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for i in asteroids:
            for s in shots:
                if i.collides_with(s):
                    log_event("asteroid_shot")
                    i.split()
                    s.kill()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        dt = (clock.tick(60) / 1000)
        for thing in drawable:
            thing.draw(screen)
        pygame.display.flip()
    


if __name__ == "__main__":
    main()
