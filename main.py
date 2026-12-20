from asteroidfield import AsteroidField
from asteroid import Asteroid
from logger import log_state
from constants import SCREEN_WIDTH
import pygame
from shot import Shot
from constants import SCREEN_HEIGHT
from player import Player
import sys
from logger import log_event
def main():
 pygame.init()
 print("Hello from asteroid!")
 print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
 print(f"Screen width: {SCREEN_WIDTH}")
 print(f"Screen height: {SCREEN_HEIGHT}")
 dt = 0.0
 x = SCREEN_WIDTH/2
 y = SCREEN_HEIGHT/2
 updatable = pygame.sprite.Group()
 drawable = pygame.sprite.Group()
 Player.containers = (updatable, drawable)
 player = Player(x,y)
 screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
 clock = pygame.time.Clock()
 asteroids = pygame.sprite.Group()
 Asteroid.containers = (asteroids, updatable, drawable)
 AsteroidField.containers = (updatable,)
 asteroid_field = AsteroidField()
 shots = pygame.sprite.Group()
 Shot.containers = (shots,updatable,drawable)
 while True:
  log_state()
  for event in pygame.event.get():
   if event.type == pygame.QUIT:
    return
  updatable.update(dt)
  for asteroid in asteroids:
   for shot in shots:
    if shot.collides_with(asteroid):
     log_event("asteroid_shot")
     asteroid.split()
     shot.kill()
   if asteroid.collides_with(player):
    log_event("player_hit")
    print("Game over!")
    sys.exit()
  screen.fill("black")
  for sprite in drawable:
   sprite.draw(screen)
  pygame.display.flip()
  dt = clock.tick(60)/1000	  
if __name__ == "__main__":
 main()
