import pygame   
from constants import * 

def main():
   
    pygame.init()
    Clock = pygame.time.Clock()
    dt = 0 # Delta time between frames
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
      
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0, 0, 0)) # Black background
        pygame.display.flip()
        Clock.tick(60)
        dt = Clock.get_time() / 1000  # Convert to seconds

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
