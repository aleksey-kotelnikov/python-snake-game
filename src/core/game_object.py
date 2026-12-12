"""Базовый класс для всех игровых объектов."""

import pygame as pg
from src.config.constants import SCREEN_CENTER, GRID_SIZE, BORDER_COLOR, DEFAULT_COLOR
from src.utils.setup import screen

class GameObject:
    """Базовый класс объекта на игровом поле.

    Attributes:
        position (tuple[int, int]): Координаты объекта (x, y).
        body_color (tuple[int, int, int]): Цвет объекта по умолчанию.
    """

    def __init__(self, body_color=DEFAULT_COLOR):
        """Инициализирует базовый объект.

        Args:
            body_color (tuple, optional): Цвет объекта. По умолчанию DEFAULT_COLOR.
        """
        self.position = SCREEN_CENTER
        self.body_color = body_color

    def draw_cell(self, position, color=None, draw_border=True):
        """Отрисовывает одну клетку (квадрат) на экране.

        Args:
            position (tuple[int, int]): Координаты клетки.
            color (tuple, optional): Цвет заливки. По умолчанию цвет объекта.
            draw_border (bool, optional): Рисовать ли рамку. По умолчанию True.
        """
        color = color or self.body_color
        rect = pg.Rect(position, (GRID_SIZE, GRID_SIZE))
        pg.draw.rect(screen, color, rect)
        if draw_border:
            pg.draw.rect(screen, BORDER_COLOR, rect, 1)

    def draw(self):
        """Абстрактный метод отрисовки. Должен быть переопределен."""
        raise NotImplementedError('Метод draw должен быть переопределен!')