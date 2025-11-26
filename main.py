import sys
import pygame   
from player import Player
from shot import Shot
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state




def main():
   
   
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0 # Delta time between frames
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    update_group = pygame.sprite.Group()
    draw_group = pygame.sprite.Group()
    asteriods = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (update_group, draw_group)
    Shot.containers = (shots, update_group, draw_group)
    Asteroid.containers = (asteriods, update_group, draw_group)
    AsteroidField.containers = update_group
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2,  SCREEN_HEIGHT / 2)

    # Main game loop 
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        update_group.update(dt)


        # check for asteroid collision with the user 
        for asteroid in asteriods:
            if asteroid.colliding(player):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            
            for shot in shots: 
                if asteroid.colliding(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
    

        screen.fill((0, 0, 0)) # Black background
        # draw objects (player, asteroids, etc)
        for obj in draw_group:
            obj.draw(screen)

        pygame.display.flip()


        dt =  clock.tick(60)/ 1000  # Convert to seconds
        
        

if __name__ == "__main__":
    main()
