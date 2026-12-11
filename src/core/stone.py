from random import randint
import pygame as pg
from src.core.game_object import GameObject
from src.config.constants import STONE_COLOR, GRID_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT
from src.utils.setup import screen


class Stone(GameObject):
    def __init__(self, positions=None, is_top=True):
        super().__init__(body_color=STONE_COLOR)
        self.is_top = is_top
        
        try:
            original_img = pg.image.load('assets/images/stone.png').convert_alpha()
            if self.is_top:
                self.image = pg.transform.scale(original_img, (GRID_SIZE, GRID_SIZE * 2))
            else:
                self.image = None
        except FileNotFoundError:
            self.image = pg.Surface((GRID_SIZE, GRID_SIZE * 2 if self.is_top else GRID_SIZE))
            self.image.fill(STONE_COLOR)
            if not self.is_top:
                self.image = None

        self.randomize_position(positions)

    def draw(self):
        if self.is_top and self.image:
            x, y = self.position
            screen.blit(self.image, (x, y))

    def randomize_position(self, positions=None):
        if positions is None:
            positions = [self.position]

        while True:
            x = randint(0, (SCREEN_WIDTH // GRID_SIZE) - 1) * GRID_SIZE
            y = randint(0, (SCREEN_HEIGHT // GRID_SIZE) - 2) * GRID_SIZE
            self.position = (x, y)
            if self.position not in positions:
                break