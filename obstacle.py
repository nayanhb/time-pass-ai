import pygame as py


class Obstacle:
    def __init__(self, x: float, size: float, space: float, WEDTH: float, speed= 200):
        self.x = x
        self.y = -size
        self.size = 0
        self.WEDTH = WEDTH
        self.space = space
        
        self.speed = speed
        
        self.rectl = py.rect.Rect((0,0), (x, size))
        self.rectr = py.rect.Rect((x + space, 0), (WEDTH - x, size))
    
    def update(self, dt):
        self.y += self.speed * dt
        self.rectl.y = self.y
        self.rectr.y = self.y
    
    def draw(self, screen):
        py.draw.rect(screen,(100,100,100),self.rectl)
        py.draw.rect(screen,(100,100,100),self.rectr)