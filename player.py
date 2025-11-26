import pygame
from constants import *
from circleshape import CircleShape
from shot import Shot

class Player(CircleShape): 
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0  # Facing up
        self.cooldown = 0

       
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def shoot(self):
        if self.cooldown > 0:
            return # still cooling down
        self.cooldown = PLAYER_SHOT_COOLDOWN
        #print("the user is shooting")
        shot =Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0,1).rotate(self.rotation) * PLAYER_SHOT_SPEED

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), width=2)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    def update(self, dt):
        keys = pygame.key.get_pressed()
        #update cooldown 
        self.cooldown -= dt
    
        #move forward
        if keys[pygame.K_w]:
            self.move(dt)

        #move backward
        if keys[pygame.K_s]:
            self.move(-dt)
    
        #rotate left
        if keys[pygame.K_a]:
            self.rotate(-dt)

        #rotate right
        if keys[pygame.K_d]:
            self.rotate(dt)

        #shoot
        if keys[pygame.K_SPACE]:
            self.shoot()

 
       


   