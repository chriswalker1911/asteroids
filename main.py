import pygame   
from constants import * 
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField



def main():
   
   
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0 # Delta time between frames
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    update_group = pygame.sprite.Group()
    draw_group = pygame.sprite.Group()
    asteriods = pygame.sprite.Group()
    
    Player.containers = (update_group, draw_group)
    Asteroid.containers = (asteriods, update_group, draw_group)
    AsteroidField.containers = update_group
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2,  SCREEN_HEIGHT / 2)

      
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        update_group.update(dt)
        for obj in asteriods:
            if obj.colliding(player):
                print("Game Over!")
                raise SystemExit

        screen.fill((0, 0, 0)) # Black background

        for obj in draw_group:
            obj.draw(screen)

        pygame.display.flip()


        dt =  clock.tick(60)/ 1000  # Convert to seconds
        
        

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
