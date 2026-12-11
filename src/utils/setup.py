"""Настройка игрового окна и времени."""
import pygame as pg
from src.config.constants import SCREEN_WIDTH, SCREEN_HEIGHT

pg.init()
pg.mixer.init()

screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)
pg.display.set_caption('Snake Game')
clock = pg.time.Clock()