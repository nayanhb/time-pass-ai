from typing import Union
import pygame as py
import math

from box import Box

import utily


class Sensor:
    def __init__(self, ai: Box):
        self.ai = ai
        self.raycount = 10
        self.raylength = 600
        self.rayspread = math.pi * 1.2

        self.rays = []
        self.readings = []

    def update(self, roadBorders, walls):
        """raycast"""
        self.rays = []
        for i in range(0, self.raycount):
            rayangle = utily.lerp(
                self.rayspread / 2, -self.rayspread / 2, i / (self.raycount - 1)
            )

            start = [self.ai.x, self.ai.y]
            end = [
                self.ai.x - math.sin(rayangle) * self.raylength,
                self.ai.y - math.cos(rayangle) * self.raylength,
            ]
            self.rays.append([start, end])
        """"""
        
        self.readings = []
        for ray in self.rays:
            self.readings.append(self.getReading(ray, roadBorders, walls))
        

    def getReading(self, ray, roadBorders, walls):
        touches = []
        
        for wall in walls:
            hitl = wall.rectl.clipline(ray)
            hitr = wall.rectr.clipline(ray)
            if hitl:
                entry,_ = hitl
                
                touches.append({
                    "x": entry[0],
                    "y": entry[1],
                    "offset": utily.length(self.ai.rect.center,entry) / utily.length(self.ai.rect.center, ray[1])
                })
            
            if hitr:
                entry,_ = hitr
                
                touches.append({
                    "x": entry[0],
                    "y": entry[1],
                    "offset": utily.length(self.ai.rect.center,entry) / utily.length(self.ai.rect.center, ray[1])
                })
        
        for border in roadBorders:
            touch = utily.getIntersection(
                ray,
                border,
            )
            
            if touch:
                touches.append(touch)
        
        if not touches:
            return None
        else:
            offsets = [touch["offset"] for touch in touches]
            minOffset = min(offsets)
            for touch in touches:
                if touch["offset"] == minOffset:
                    return touch

    def draw(self, screen):
        for ray,reading in zip(self.rays,self.readings):
            end = ray[1]
            if reading:
                end = reading["x"],reading["y"]
                py.draw.circle(screen,(200,0,0),end,10)
            py.draw.line(screen, (200, 0, 0), ray[0], end, 2)
