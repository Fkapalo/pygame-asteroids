import pygame
import sys
from constants import *
from player import Player
from asteroids import Asteroid
from asteroidfield import AsteroidField

def main():
    pygame.init()
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    
    drawable = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()


    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable,drawable)
    AsteroidField.containers = (updatable)


    player = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))
    AsteroidFields = AsteroidField()
    
   

    
    

    while True:
       for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 
            
       screen.fill("black")
       updatable.update(dt)
       
       for asteroid in asteroids:
           if asteroid.collision(player) == True:
               print("Game over!")
               sys.exit()
               
       for drawables in drawable:
           drawables.draw(screen)
       pygame.display.flip()
       dt = clock.tick(60) /1000
    
    


if __name__ == "__main__":
    main()
