import pygame as pg
from random import uniform, randint
from constants import GRID_SIZE


class Particle:
    def __init__(self, x, y, color=(255, 0, 0)):
        self.x = x
        self.y = y
        self.vx = uniform(-4, 4)
        self.vy = uniform(-4, 4)
        self.lifetime = 20
        self.color = color
        self.size = randint(2, 5)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.lifetime -= 1

    def draw(self, screen):
        if self.lifetime > 0:
            rect = pg.Rect(self.x, self.y, self.size, self.size)
            pg.draw.rect(screen, self.color, rect)


class ParticleSystem:
    def __init__(self):
        self.particles = []

    def emit(self, x, y, color=(255, 0, 0)):
        center_x = x + GRID_SIZE // 2
        center_y = y + GRID_SIZE // 2
        
        for _ in range(15):
            self.particles.append(Particle(center_x, center_y, color))

    def update_and_draw(self, screen):
        for particle in self.particles[:]:
            particle.update()
            particle.draw(screen)
            
            if particle.lifetime <= 0:
                self.particles.remove(particle)