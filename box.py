import pygame as py


class Box:
    def __init__(self, x: float, y: float, size: float):
        self.x, self.y = x, y
        self.size = size
        self.rect = py.Rect((0,0),(size,size))
        self.rect.center = x,y

    def update(self, dx: float, dt: float):
        speed = 590
        if dx > 0:
            self.x += speed * dt
            self.rect.centerx = self.x  # ty: ignore[invalid-assignment]
        elif dx < 0:
            self.x -= speed * dt
            self.rect.centerx = self.x  # ty: ignore[invalid-assignment]

    def draw(self, screen: py.Surface):
        py.draw.rect(screen,(0,200,0),self.rect)