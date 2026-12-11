import pygame as pg
from src.config.constants import SCREEN_CENTER, GRID_SIZE, BORDER_COLOR, DEFAULT_COLOR
from src.utils.setup import screen

class GameObject:
    def __init__(self, body_color=DEFAULT_COLOR):
        self.position = SCREEN_CENTER
        self.body_color = body_color

    def draw_cell(self, position, color=None, draw_border=True):
        color = color or self.body_color
        rect = pg.Rect(position, (GRID_SIZE, GRID_SIZE))
        pg.draw.rect(screen, color, rect)
        if draw_border:
            pg.draw.rect(screen, BORDER_COLOR, rect, 1)

    def draw(self):
        raise NotImplementedError('Метод draw должен быть переопределен!')