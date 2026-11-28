import pygame as pg

from constants import (
    SCREEN_CENTER,
    GRID_SIZE,
    BORDER_COLOR,
    DEFAULT_COLOR,
)
from setup import screen


class GameObject:
    """Базовый класс всех игровых объектов на поле."""

    def __init__(self, body_color=DEFAULT_COLOR):
        self.position = SCREEN_CENTER
        self.body_color = body_color

    def draw_cell(self, position, color=None, draw_border=True):
        pass

    def draw(self):
        pass