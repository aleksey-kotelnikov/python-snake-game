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
        """Инициализирует базовые параметры объекта."""
        self.position = SCREEN_CENTER
        self.body_color = body_color

    def draw_cell(self, position, color=None, draw_border=True):
        """Отрисовывает одну ячейку (квадрат) в заданной позиции."""
        color = color or self.body_color

        rect = pg.Rect(position, (GRID_SIZE, GRID_SIZE))
        pg.draw.rect(screen, color, rect)

        if draw_border:
            pg.draw.rect(screen, BORDER_COLOR, rect, 1)

    def draw(self):
        """Абстрактный метод отрисовки."""
        raise NotImplementedError(
            'Метод draw должен быть переопределен!'
        )