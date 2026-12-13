import pygame as py
import random

import box
import obstacle
import sensor

py.init()

clock = py.time.Clock()
screen = py.display.set_mode((0,0),py.FULLSCREEN)
WIDTH,HEIGHT = screen.get_size()

plr = box.Box(WIDTH//2, HEIGHT-300,100)
plrsens = sensor.Sensor(plr)

walls = []
spawn_timer, spawn_intervel = 1,3

borders = ((10,0),(10,HEIGHT)),((WIDTH - 10,0),(WIDTH - 10,HEIGHT))

running = True
while running:
    dt = clock.tick(60)/1000
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False
    
    mouse = py.mouse.get_pos()
    if (
        mouse[0] < 300 and py.mouse.get_pressed()[0]
        and 0 + plr.size // 2 < plr.x
    ):
        plr.update(-1,dt)
        
    if (
        mouse[0] > WIDTH - 300 and py.mouse.get_pressed()[0]
        and plr.x < WIDTH - plr.size // 2
    ):
        plr.update(1,dt)
    
    plrsens.update(borders,walls)
    
    spawn_timer += dt
    if spawn_timer > spawn_intervel:
        walls.append(obstacle.Obstacle(random.uniform(0,WIDTH - 300),200,300,WIDTH))
        spawn_timer = 0
        
    walls = [wall for wall in walls if wall.y < HEIGHT - 200]
    for wall in walls:
        wall.update(dt)
        if plr.rect.colliderect(wall.rectl) or plr.rect.colliderect(wall.rectr):
            running = False
    
    screen.fill((15,20,18))
    
    for wall in walls:
        wall.draw(screen)
    plr.draw(screen)
    plrsens.draw(screen)
    
    py.display.flip()

py.quit()