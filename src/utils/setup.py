"""Модуль инициализации Pygame.

Настраивает окно, игровые часы и аудиомикшер.
"""

import pygame as pg
from src.config.constants import SCREEN_WIDTH, SCREEN_HEIGHT

pg.init()
pg.mixer.init()

screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)
"""Surface: Главный экран игры."""

pg.display.set_caption('Snake Game')

try:
    icon = pg.image.load('assets/images/icon.png')
    pg.display.set_icon(icon)
except FileNotFoundError:
    pass

clock = pg.time.Clock()
"""Clock: Объект для контроля FPS."""