"""Настройка игрового окна и времени."""
import pygame as pg
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

pg.init()
pg.mixer.init()

screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)
pg.display.set_caption('Змейка')
clock = pg.time.Clock()