import pygame
import random

#Class for sprites
class FallingSprite:
    def __init__(self, image, gravity=0.05):
        self.y = None
        self.image = image
        self.gravity = gravity
        self.rect = image.get_rect()
        self.velocity = 2.0
        self.reset()

    def reset(self):
        self.rect.x = random.randint(50,750)
        self.rect.y = random.randint(0,10)
        self.y = float(self.rect.y)
        self.velocity = 2.0

    def update(self):
        self.velocity += self.gravity
        self.y += self.velocity
        self.rect.y = int(self.y)
        if self.rect.y > 470:
            self.reset()

    def draw(self,screen):
        screen.blit(self.image,self.rect)

class Capybara:
    def __init__(self,image):
        self.image = image
        self.rect = image.get_rect()
        self.reset()

    def reset(self):
        self.rect.x = 250
        self.rect.y = 450

    def move(self):
        keys = pygame.key.get_pressed()
        move_left = keys[pygame.K_LEFT]
        move_right = keys[pygame.K_RIGHT]
        # Touch / mouse: hold the left half to go left, the right half to go right
        if pygame.mouse.get_pressed()[0]:
            if pygame.mouse.get_pos()[0] < 400:
                move_left = True
            else:
                move_right = True
        if move_left:
            self.rect.x -= 6
        if move_right:
            self.rect.x += 6
        # Keep capybara inside the screen
        if self.rect.x < 0:
            self.rect.x = 0
        if self.rect.x > 700:
            self.rect.x = 700

    def draw(self,screen):
        screen.blit(self.image,self.rect)