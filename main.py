import pygame   
from constants import * 
from player import Player


def main():
   
   
    pygame.init()
    Clock = pygame.time.Clock()
    dt = 0 # Delta time between frames
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2,  SCREEN_HEIGHT / 2)
      
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0, 0, 0)) # Black background
        player.draw(screen)
        pygame.display.flip()
        Clock.tick(60)
        dt = Clock.get_time() / 1000  # Convert to seconds
        

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
