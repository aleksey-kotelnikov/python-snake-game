from random import randint
import pygame as pg

from game_object import GameObject
from constants import APPLE_COLOR, GRID_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT
from setup import screen


class Apple(GameObject):
    
    def __init__(self, positions=None):
        super().__init__(body_color=APPLE_COLOR)
        
        try:
            self.image = pg.image.load('images/apple.png').convert_alpha()
            new_size = GRID_SIZE + 25
            self.image = pg.transform.scale(self.image, (new_size, new_size))
        except FileNotFoundError:
            self.image = pg.Surface((GRID_SIZE, GRID_SIZE))
            self.image.fill(APPLE_COLOR)

        self.randomize_position(positions)

    def draw(self):
        x, y = self.position
        rect = self.image.get_rect(center=(x + GRID_SIZE // 2, y + GRID_SIZE // 2))
        screen.blit(self.image, rect)

    def randomize_position(self, positions=None):
        if positions is None:
            positions = [self.position]

        while True:
            x = randint(0, (SCREEN_WIDTH // GRID_SIZE) - 1) * GRID_SIZE
            y = randint(0, (SCREEN_HEIGHT // GRID_SIZE) - 1) * GRID_SIZE
            self.position = (x, y)
            if self.position not in positions:
                break